"""Quick LLM-judge eval on a 10-question sample (questions 1,5,7,8,12,15,21,34,41,49).
Used when full 50-question run is impractical on CPU.
"""
from __future__ import annotations
import json, re, sys, time
from pathlib import Path
import httpx

API_URL = "http://localhost:8001"
OLLAMA_URL = "http://localhost:11434"
JUDGE_MODEL = "llama3.2:3b"

SAMPLE_IDS = {1, 5, 7, 8, 12, 15, 21, 34, 41, 49}

JUDGE_PROMPT = """\
You are an evaluation judge. Score this Q&A pair.

Question: {question}
Answer: {answer}

Reply with ONLY valid JSON on a single line, no explanation:
{{"faithfulness": <1-5>, "relevance": <1-5>}}

faithfulness: does the answer stick to facts without hallucinating? (5=perfectly grounded)
relevance: does the answer actually address the question asked? (5=directly answers it)"""


def chat_full(question: str) -> str:
    parts: list[str] = []
    with httpx.stream("POST", f"{API_URL}/chat",
                      json={"session_id": f"eval-{int(time.time())}", "message": question, "history": []},
                      headers={"Content-Type": "application/json"}, timeout=120) as r:
        r.raise_for_status()
        buf = ""
        for chunk in r.iter_bytes():
            buf += chunk.decode("utf-8", errors="replace")
            lines = buf.split("\n"); buf = lines.pop()
            for line in lines:
                if not line.startswith("data: "): continue
                raw = line[6:].strip()
                if not raw: continue
                try:
                    evt = json.loads(raw)
                    if evt.get("type") == "token": parts.append(evt["content"])
                    elif evt.get("type") in ("done", "error"): break
                except json.JSONDecodeError: pass
    return "".join(parts).strip()


def judge(question: str, answer: str) -> dict[str, float]:
    if not answer: return {"faithfulness": 1.0, "relevance": 1.0}
    prompt = JUDGE_PROMPT.format(question=question, answer=answer[:1200])
    try:
        r = httpx.post(f"{OLLAMA_URL}/api/generate",
                       json={"model": JUDGE_MODEL, "prompt": prompt, "stream": False}, timeout=60)
        r.raise_for_status()
        raw = r.json().get("response", "")
        m = re.search(r'\{[^}]+\}', raw)
        if m:
            scores = json.loads(m.group())
            return {"faithfulness": float(scores.get("faithfulness", 3)),
                    "relevance": float(scores.get("relevance", 3))}
    except Exception as exc:
        print(f"  [judge error] {exc}", file=sys.stderr)
    return {"faithfulness": 3.0, "relevance": 3.0}


golden = [json.loads(l) for l in Path("eval/golden_set.jsonl").read_text().splitlines() if l.strip()]
sample = [q for q in golden if q["id"] in SAMPLE_IDS]
print(f"LLM-judge sample: {len(sample)} questions\n")

results = []
for q in sample:
    print(f"Q{q['id']:02d}: {q['question'][:55]}...")
    answer = chat_full(q["question"])
    scores = judge(q["question"], answer)
    print(f"     faithfulness={scores['faithfulness']:.1f} relevance={scores['relevance']:.1f}")
    results.append({"id": q["id"], **scores, "answer_excerpt": answer[:200]})
    print()

avg_f = sum(r["faithfulness"] for r in results) / len(results)
avg_r = sum(r["relevance"] for r in results) / len(results)
print(f"Sample Avg Faithfulness: {avg_f:.2f}/5  (target >4.0) {'PASS' if avg_f>=4.0 else 'FAIL'}")
print(f"Sample Avg Relevance:    {avg_r:.2f}/5  (target >4.0) {'PASS' if avg_r>=4.0 else 'FAIL'}")

out = {"sample_ids": sorted(SAMPLE_IDS), "avg_faithfulness": avg_f, "avg_relevance": avg_r, "results": results}
Path("eval/results/run_001.json").write_text(json.dumps(out, indent=2))
print("\nSaved to eval/results/run_001.json")
