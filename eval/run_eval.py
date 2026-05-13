"""Evaluation script for EnlightCloud RAG backend.

Metrics:
  - Retrieval Recall@5: expected_section appears in top-5 search results
  - Answer Faithfulness: LLM-as-judge 1-5
  - Answer Relevance: LLM-as-judge 1-5

Usage:
  python eval/run_eval.py [--api-url URL] [--ollama-url URL] [--out FILE]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

import httpx

API_URL = "http://localhost:8001"
OLLAMA_URL = "http://localhost:11434"
JUDGE_MODEL = "llama3.2:3b"
RESULTS_DIR = Path(__file__).parent / "results"

JUDGE_PROMPT = """\
You are an evaluation judge. Score this Q&A pair.

Question: {question}
Answer: {answer}

Reply with ONLY valid JSON on a single line, no explanation:
{{"faithfulness": <1-5>, "relevance": <1-5>}}

faithfulness: does the answer stick to facts without hallucinating? (5=perfectly grounded)
relevance: does the answer actually address the question asked? (5=directly answers it)"""


def search(client: httpx.Client, api_url: str, question: str, top_k: int = 5) -> list[dict[str, Any]]:
    """POST /search and return cards list."""
    r = client.post(
        f"{api_url}/search",
        json={"query": question, "top_k": top_k},
        timeout=30,
    )
    r.raise_for_status()
    return r.json().get("cards", [])


def chat_full(api_url: str, question: str) -> str:
    """POST /chat, collect all SSE token events, return full answer text."""
    answer_parts: list[str] = []
    with httpx.stream(
        "POST",
        f"{api_url}/chat",
        json={"session_id": f"eval-{int(time.time())}", "message": question, "history": []},
        headers={"Content-Type": "application/json"},
        timeout=120,
    ) as r:
        r.raise_for_status()
        buf = ""
        for chunk in r.iter_bytes():
            buf += chunk.decode("utf-8", errors="replace")
            lines = buf.split("\n")
            buf = lines.pop()
            for line in lines:
                if not line.startswith("data: "):
                    continue
                raw = line[6:].strip()
                if not raw:
                    continue
                try:
                    evt = json.loads(raw)
                    if evt.get("type") == "token":
                        answer_parts.append(evt["content"])
                    elif evt.get("type") in ("done", "error"):
                        break
                except json.JSONDecodeError:
                    pass
    return "".join(answer_parts).strip()


def judge(ollama_url: str, question: str, answer: str) -> dict[str, float]:
    """Call Ollama LLM-as-judge. Returns faithfulness and relevance scores."""
    if not answer:
        return {"faithfulness": 1.0, "relevance": 1.0}

    prompt = JUDGE_PROMPT.format(question=question, answer=answer[:1200])
    try:
        r = httpx.post(
            f"{ollama_url}/api/generate",
            json={"model": JUDGE_MODEL, "prompt": prompt, "stream": False},
            timeout=60,
        )
        r.raise_for_status()
        raw = r.json().get("response", "")
        # Extract first JSON object from response
        m = re.search(r'\{[^}]+\}', raw)
        if m:
            scores = json.loads(m.group())
            return {
                "faithfulness": float(scores.get("faithfulness", 3)),
                "relevance": float(scores.get("relevance", 3)),
            }
    except Exception as exc:
        print(f"    [judge error] {exc}", file=sys.stderr)
    return {"faithfulness": 3.0, "relevance": 3.0}


def recall_hit(cards: list[dict[str, Any]], expected_section: str) -> bool:
    """True if any returned card's section matches expected_section."""
    expected = expected_section.lower()
    for card in cards:
        section = (card.get("section") or "").lower()
        url = (card.get("url") or "").lower()
        if section == expected or expected in url:
            return True
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Run RAG evaluation")
    parser.add_argument("--api-url", default=API_URL)
    parser.add_argument("--ollama-url", default=OLLAMA_URL)
    parser.add_argument("--out", default=None, help="Output JSON path (default: results/run_NNN.json)")
    parser.add_argument("--skip-llm", action="store_true", help="Skip LLM judge (retrieval only)")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    golden_path = Path(__file__).parent / "golden_set.jsonl"
    questions = [json.loads(l) for l in golden_path.read_text().splitlines() if l.strip()]
    print(f"Loaded {len(questions)} golden questions")
    print(f"API: {args.api_url}   Ollama: {args.ollama_url}\n")

    results: list[dict[str, Any]] = []

    with httpx.Client() as client:
        for q in questions:
            qid = q["id"]
            question = q["question"]
            expected_section = q["expected_section"]
            print(f"Q{qid:02d}: {question[:55]}...")

            # --- Retrieval ---
            try:
                cards = search(client, args.api_url, question)
                hit = recall_hit(cards, expected_section)
                top_sections = [c.get("section", "") for c in cards[:3]]
                print(f"       retrieval: {'HIT' if hit else 'MISS'} | top sections: {top_sections}")
            except Exception as exc:
                print(f"       retrieval ERROR: {exc}", file=sys.stderr)
                cards = []
                hit = False

            # --- Answer + judge ---
            faithfulness = 3.0
            relevance = 3.0
            answer = ""

            if not args.skip_llm:
                try:
                    answer = chat_full(args.api_url, question)
                    scores = judge(args.ollama_url, question, answer)
                    faithfulness = scores["faithfulness"]
                    relevance = scores["relevance"]
                    print(f"       judge: faithfulness={faithfulness:.1f} relevance={relevance:.1f}")
                except Exception as exc:
                    print(f"       chat/judge ERROR: {exc}", file=sys.stderr)

            results.append({
                "id": qid,
                "question": question,
                "expected_section": expected_section,
                "retrieval_hit": hit,
                "top_cards": [{"section": c.get("section"), "title": c.get("title"), "url": c.get("url")} for c in cards[:5]],
                "answer_excerpt": answer[:300] if answer else "",
                "faithfulness": faithfulness,
                "relevance": relevance,
            })
            print()

    # --- Aggregate ---
    hits = sum(1 for r in results if r["retrieval_hit"])
    total = len(results)
    recall = hits / total * 100
    avg_faith = sum(r["faithfulness"] for r in results) / total
    avg_rel = sum(r["relevance"] for r in results) / total

    misses = [r for r in results if not r["retrieval_hit"]]

    print("=" * 60)
    print("EVALUATION RESULTS")
    print("=" * 60)
    print(f"Recall@5:         {hits}/{total} = {recall:.1f}%  (target: >80%)")
    if not args.skip_llm:
        print(f"Avg Faithfulness: {avg_faith:.2f}/5  (target: >4.0)")
        print(f"Avg Relevance:    {avg_rel:.2f}/5  (target: >4.0)")
    print()

    if misses:
        print(f"Top misses ({len(misses)} questions where retrieval failed):")
        for r in misses[:10]:
            top = r["top_cards"][0]["section"] if r["top_cards"] else "none"
            print(f"  Q{r['id']:02d} [{r['expected_section']}] → got [{top}]: {r['question'][:60]}")
    print()

    # Pass/fail
    recall_pass = recall >= 80
    faith_pass = avg_faith >= 4.0 or args.skip_llm
    rel_pass = avg_rel >= 4.0 or args.skip_llm

    print(f"Recall@5 {'PASS' if recall_pass else 'FAIL'} ({recall:.1f}% {'≥' if recall_pass else '<'} 80%)")
    if not args.skip_llm:
        print(f"Faithfulness {'PASS' if faith_pass else 'FAIL'} ({avg_faith:.2f} {'≥' if faith_pass else '<'} 4.0)")
        print(f"Relevance {'PASS' if rel_pass else 'FAIL'} ({avg_rel:.2f} {'≥' if rel_pass else '<'} 4.0)")
    print()

    # Save results
    if args.out:
        out_path = Path(args.out)
    else:
        existing = sorted(RESULTS_DIR.glob("run_*.json"))
        next_n = len(existing) + 1
        out_path = RESULTS_DIR / f"run_{next_n:03d}.json"

    summary = {
        "recall_at_5": recall,
        "hits": hits,
        "total": total,
        "avg_faithfulness": avg_faith,
        "avg_relevance": avg_rel,
        "pass_recall": recall_pass,
        "pass_faithfulness": faith_pass,
        "pass_relevance": rel_pass,
        "results": results,
    }
    out_path.write_text(json.dumps(summary, indent=2))
    print(f"Full results saved to: {out_path}")


if __name__ == "__main__":
    main()
