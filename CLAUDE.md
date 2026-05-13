# CLAUDE.md — EnlightCloud RAG Chatbot

> This file is the single source of truth for the AI assistant working on this project.
> Read this before writing any code. Follow every section.

---

## 1. Project Overview

We are building a **production-grade RAG (Retrieval-Augmented Generation) chatbot** for
[docs.enlightcloud.com](https://docs.enlightcloud.com/latest/). It is embedded directly on the
docs site as a floating corner widget that delivers both a conversational answer and relevant
doc-card suggestions for every query — similar to Azure Marketplace's "Ask AI for suggestions"
feature.

### What it does
- User clicks a floating bubble (bottom-right corner) on any docs page
- Types a natural-language question about EnlightCloud / eNlight 360°
- Gets a **streaming conversational answer** (grounded in the docs, with inline citations)
- Gets **3-5 source doc cards** (title, excerpt, section tag, "Read more" link)
- Sees **suggested follow-up questions** based on the answer
- Can give thumbs up/down feedback on each response

### What it does NOT do
- Answer questions outside the EnlightCloud docs scope (hard fallback)
- Store conversation history across sessions (session-scoped only, in Redis)
- Authenticate users (anonymous, no PII collection)
- Support multiple languages (English only, v1)

---

## 2. Corpus Facts

| Property | Value |
|---|---|
| Source | `docs.enlightcloud.com/latest/` (scraped) |
| Total files | 119 Markdown files |
| Total words | ~147,000 |
| Estimated tokens | ~200,000 |
| Key sections | Cloud, Terraform, API, Patch Management, IAM, IPAM, Security Groups, Getting Started, How-to |
| Excluded sections | change_logs (31 files — low-value for Q&A) |
| Encoding issues | `Â¶`, `â`, `â¢` artifacts from HTML→MD conversion — must be cleaned |
| PDF | Not available (empty folder in corpus) |

---

## 3. Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  INGESTION PIPELINE (one-time + scheduled re-index)             │
│                                                                  │
│  Corpus MD ──► Cleaner ──► Chunker ──► Embedder ──► Qdrant     │
│  (119 files)   (encoding)  (500-800   (bge-small)  (vector DB) │
│                            tok, 100                             │
│                            overlap)                             │
└─────────────────────────────────────────────────────────────────┘
                                              │
                                     (index persisted)
                                              │
┌─────────────────────────────────────────────────────────────────┐
│  RUNTIME QUERY PIPELINE                                          │
│                                                                  │
│  Widget ──► FastAPI ──► Retriever ──► Reranker ──► Llama 3.2   │
│  (React)    /chat        BM25 +        MiniLM        3B via     │
│             /search      vector        cross-enc     Ollama     │
│             /feedback    top-20                                  │
│                          ──► top-5                              │
│                                                                  │
│  ◄──────────────────── streaming SSE + doc cards ──────────────│
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  INFRASTRUCTURE (Docker Compose)                                 │
│                                                                  │
│  Ollama │ Qdrant │ Redis │ Nginx │ Prometheus │ Grafana         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 4. Tech Stack

### LLM
| Component | Choice | Reason |
|---|---|---|
| Model | **Llama 3.2 3B Instruct** | Self-hosted, open-source, 128K context, low VRAM (~2-4GB) |
| Serving | **Ollama** | Zero-ops local serving, simple REST API, GPU auto-detection |
| Fallback | llama.cpp (CPU) | If no GPU available — slower but functional |

> Note: Llama 3.2 3B is lightweight. RAG quality depends heavily on retrieval precision.
> Retrieval quality is therefore the most important thing to get right.

### Embeddings
| Component | Choice |
|---|---|
| Model | `BAAI/bge-small-en-v1.5` (33M params, 384-dim) |
| Library | `sentence-transformers` |
| Runs on | CPU (fast enough for ingestion + query-time embedding) |
| Dimensionality | 384 |

### Reranker
| Component | Choice |
|---|---|
| Model | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| Library | `sentence-transformers` CrossEncoder |
| Purpose | Re-score top-20 retrieved chunks → select top-5 for LLM context |

### Vector Database
| Component | Choice |
|---|---|
| DB | **Qdrant** (Docker container, persisted volume) |
| Collection | `enlightcloud_docs` |
| Distance metric | Cosine |
| Payload filters | `section`, `source_url`, `title` |

### Sparse Retrieval
| Component | Choice |
|---|---|
| Method | BM25 via `rank_bm25` library |
| Index | In-memory, rebuilt on startup from chunk store |
| Purpose | Keyword fallback for exact-match queries (version numbers, CLI flags) |

### Backend
| Component | Choice |
|---|---|
| Framework | **FastAPI** (Python 3.11) |
| RAG orchestration | **LlamaIndex** (QueryEngine, ContextChatEngine) |
| Streaming | Server-Sent Events (SSE) via `sse-starlette` |
| Session store | **Redis** (TTL 30 min per session) |
| Config | Pydantic Settings v2 (`.env` file) |
| Logging | `structlog` (JSON output) |
| Validation | Pydantic v2 models on all request/response schemas |

### Frontend Widget
| Component | Choice |
|---|---|
| Framework | **React 18** + TypeScript |
| Build tool | **Vite** (outputs single ESM bundle) |
| Styling | Tailwind CSS (scoped, no global pollution) |
| SSE client | Native `EventSource` |
| Embed | One `<script>` tag in docs site HTML template |
| Size target | < 150 KB gzipped |

### Infrastructure
| Service | Image | Purpose |
|---|---|---|
| `ollama` | `ollama/ollama` | Serves Llama 3.2 3B |
| `qdrant` | `qdrant/qdrant` | Vector search |
| `redis` | `redis:7-alpine` | Sessions, response cache |
| `api` | Custom (Python 3.11-slim) | FastAPI backend |
| `nginx` | `nginx:alpine` | Reverse proxy, CORS, static widget serve |
| `prometheus` | `prom/prometheus` | Metrics scraping |
| `grafana` | `grafana/grafana` | Dashboards |

### Dev tooling
- `ruff` — Python linter + formatter
- `pytest` + `pytest-asyncio` — backend tests
- `mypy` — type checking
- `pre-commit` — hooks (ruff, mypy, trailing whitespace)
- `vitest` — frontend unit tests
- `playwright` — widget E2E tests

---

## 5. Repository Structure

```
enlightcloud-rag/
│
├── CLAUDE.md                          ← this file
├── .env.example                       ← env var template
├── .env                               ← local secrets (gitignored)
├── docker-compose.yml                 ← full stack
├── docker-compose.dev.yml             ← dev overrides (hot reload)
├── .pre-commit-config.yaml
├── pyproject.toml                     ← Python project config (ruff, mypy, pytest)
│
├── ingestion/                         ← Phase 1
│   ├── __init__.py
│   ├── clean.py                       ← Fix encoding artifacts, strip boilerplate
│   ├── chunk.py                       ← Header-aware text splitter
│   ├── embed.py                       ← bge-small embedding + Qdrant upsert
│   ├── bm25_builder.py                ← Build + pickle BM25 index
│   ├── pipeline.py                    ← Orchestrates clean → chunk → embed → index
│   └── tests/
│       ├── test_clean.py
│       └── test_chunk.py
│
├── backend/                           ← Phase 2
│   ├── app/
│   │   ├── main.py                    ← FastAPI app factory
│   │   ├── core/
│   │   │   ├── config.py              ← Pydantic Settings
│   │   │   ├── logging.py             ← structlog setup
│   │   │   └── lifespan.py            ← startup/shutdown (load models, connect DB)
│   │   ├── routes/
│   │   │   ├── chat.py                ← POST /chat (SSE streaming)
│   │   │   ├── search.py              ← POST /search (doc cards, no LLM)
│   │   │   └── feedback.py            ← POST /feedback (thumbs up/down)
│   │   ├── rag/
│   │   │   ├── retriever.py           ← Hybrid BM25 + Qdrant retrieval
│   │   │   ├── reranker.py            ← CrossEncoder re-scoring
│   │   │   ├── llm_client.py          ← Ollama streaming client
│   │   │   ├── prompt_builder.py      ← System prompt, context injection, citations
│   │   │   └── guardrails.py          ← Scope check, prompt injection filter
│   │   ├── models/
│   │   │   ├── requests.py            ← ChatRequest, SearchRequest, FeedbackRequest
│   │   │   └── responses.py           ← ChatChunk, DocCard, SearchResponse
│   │   └── services/
│   │       ├── session.py             ← Redis session manager
│   │       └── cache.py               ← Response cache (skip LLM for repeated queries)
│   ├── tests/
│   │   ├── test_retriever.py
│   │   ├── test_reranker.py
│   │   ├── test_chat_route.py
│   │   └── conftest.py
│   └── Dockerfile
│
├── widget/                            ← Phase 3
│   ├── src/
│   │   ├── main.tsx                   ← Mount point (injects <Widget /> into DOM)
│   │   ├── Widget.tsx                 ← Root component (bubble + panel)
│   │   ├── components/
│   │   │   ├── ChatPanel.tsx          ← Panel: header, messages, input
│   │   │   ├── MessageList.tsx        ← Streaming message renderer
│   │   │   ├── DocCard.tsx            ← Individual source card
│   │   │   ├── SuggestedQuestions.tsx ← Follow-up chips
│   │   │   └── FeedbackBar.tsx        ← Thumbs up/down
│   │   ├── hooks/
│   │   │   ├── useChat.ts             ← SSE chat state machine
│   │   │   └── useSession.ts          ← Session ID persistence
│   │   ├── api/
│   │   │   └── client.ts              ← fetch wrappers for /chat, /search, /feedback
│   │   └── styles/
│   │       └── widget.css             ← Tailwind + CSS custom props for branding
│   ├── public/
│   │   └── widget-loader.js           ← Thin loader: injects <script type=module>
│   ├── index.html                     ← Dev sandbox page
│   ├── vite.config.ts
│   ├── tsconfig.json
│   └── package.json
│
├── eval/                              ← Phase 4
│   ├── golden_set.jsonl               ← 50 Q&A pairs (10 listed in this file)
│   ├── run_eval.py                    ← Retrieval recall@k + LLM-as-judge scoring
│   └── results/                       ← Eval run outputs (gitignored)
│
├── nginx/
│   └── nginx.conf
│
├── prometheus/
│   └── prometheus.yml
│
└── scripts/
    ├── reindex.sh                     ← Trigger fresh ingestion pipeline
    └── smoke_test.sh                  ← Hit every endpoint after deploy
```

---

## 6. API Contracts

### POST /chat
```json
// Request
{
  "session_id": "uuid-string",
  "message": "How do I enable auto-scaling on a VM?",
  "history": [
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."}
  ]
}

// Response: SSE stream
// Each event is one of:

data: {"type": "token", "content": "eNlight"}
data: {"type": "token", "content": " 360°"}
data: {"type": "cards", "cards": [
  {
    "title": "Auto-scaling configuration",
    "excerpt": "Set CPU and RAM thresholds...",
    "url": "https://docs.enlightcloud.com/latest/Cloud/VM/",
    "section": "Cloud",
    "score": 0.91
  }
]}
data: {"type": "suggestions", "questions": ["How do scaling thresholds work?", "What is the cost model?"]}
data: {"type": "done", "message_id": "uuid"}
data: {"type": "error", "message": "Could not retrieve relevant docs."}
```

### POST /search
```json
// Request
{ "query": "auto-scaling VM", "top_k": 5 }

// Response (synchronous JSON, no LLM)
{
  "cards": [
    {
      "title": "Auto-scaling configuration",
      "excerpt": "...",
      "url": "...",
      "section": "Cloud",
      "score": 0.91
    }
  ]
}
```

### POST /feedback
```json
// Request
{ "message_id": "uuid", "rating": 1, "comment": "optional free text" }

// Response
{ "ok": true }
```

---

## 7. Prompt Design

### System prompt (used in `/chat`)
```
You are the EnlightCloud documentation assistant. Your only knowledge source is
the provided context from docs.enlightcloud.com.

Rules:
1. Answer ONLY from the provided context. Do not use general knowledge.
2. If the context does not contain enough information, say:
   "I couldn't find a clear answer in the docs. Please check
   docs.enlightcloud.com or contact support@esds.co.in."
3. Cite sources using [1], [2] notation inline, matching the numbered context blocks.
4. Be concise. Prefer bullet points for step-by-step instructions.
5. Never make up feature names, API endpoints, or configuration values.
6. Keep answers under 300 words unless the question explicitly asks for detail.

Context:
{context_blocks}

Conversation history:
{history}

User question: {question}
```

### Context block format
```
[1] Source: Cloud / VM Management
URL: https://docs.enlightcloud.com/latest/Cloud/VM/
---
{chunk_text}
```

---

## 8. Retrieval Strategy

```
Query
  │
  ├── embed (bge-small-en) ──► Qdrant cosine search, top-20
  │
  └── tokenize ──────────────► BM25 rank, top-20
                                   │
                    Reciprocal Rank Fusion (RRF, k=60)
                                   │
                             Merged top-20
                                   │
                     CrossEncoder rerank → top-5
                                   │
                          LLM context window
```

RRF score formula: `score = Σ 1 / (k + rank_i)` where k=60.

Confidence threshold: if the top reranked score < 0.3, skip LLM and return the
"I couldn't find" fallback directly. This prevents hallucination on out-of-scope queries.

---

## 9. Chunking Strategy

- **Splitter**: Header-aware — never split mid-section (H1/H2/H3 boundaries are hard stops)
- **Chunk size**: 600 tokens target, 800 max
- **Overlap**: 100 tokens (preserves cross-sentence context)
- **Metadata per chunk**:
  ```json
  {
    "chunk_id": "uuid",
    "source_url": "https://docs.enlightcloud.com/latest/Cloud/VM/",
    "title": "VM Management",
    "section": "Cloud",
    "breadcrumbs": "Cloud / VM",
    "heading_path": "VM > VM Create > Configure Flavor",
    "word_count": 312,
    "char_count": 1847,
    "indexed_at": "2026-05-06T10:00:00Z"
  }
  ```
- **Excluded**: `change_logs/` section (31 files, not useful for Q&A)
- **Expected output**: ~500-700 chunks from 88 retained files

---

## 10. Widget Behaviour Spec

### States
1. **Collapsed** — floating bubble (40px circle), bottom-right, z-index 9999
2. **Open / idle** — 380px wide panel, no history, shows 3 starter questions
3. **Open / loading** — input disabled, spinner next to user message
4. **Open / streaming** — answer tokens appear word-by-word, doc cards appear after `cards` event
5. **Open / error** — error banner, retry button

### Starter questions (shown on open)
1. How do I create a new virtual machine?
2. What hypervisors does eNlight 360° support?
3. How does auto-scaling work?

### UX rules
- Panel opens as slide-up animation (200ms ease-out)
- Streaming: render tokens into a `<pre>`-style block, auto-scroll to bottom
- Doc cards appear below the answer, not before it (wait for `cards` event)
- Each doc card has a "Read more →" link opening the source URL in a new tab
- Citation numbers `[1]` in answer text are clickable — scroll to matching card
- Feedback thumbs appear below every completed answer (not during streaming)
- Max 10 messages in the visible history (oldest pruned from display, kept in session)
- Mobile: widget is full-width bottom sheet instead of corner panel

### Embed snippet (drop into docs site HTML template)
```html
<!-- EnlightCloud AI Assistant -->
<script
  src="https://cdn.enlightcloud.com/ai-widget/widget-loader.js"
  data-api-url="https://api.enlightcloud.com/rag"
  data-primary-color="#0066CC"
  data-widget-title="Ask EnlightCloud"
  async
></script>
```

---

## 11. Evaluation — 50 Golden Questions (sample 10)

The full `eval/golden_set.jsonl` has 50 entries. The first 10 seed questions:

```jsonl
{"id":1,"question":"How do I create a new virtual machine in eNlight 360°?","expected_section":"Cloud"}
{"id":2,"question":"What are the supported hypervisors in EnlightCloud?","expected_section":"Cloud"}
{"id":3,"question":"How does vertical auto-scaling work and how do I enable it?","expected_section":"Cloud"}
{"id":4,"question":"What is the installation requirement for eNlight 360° v9.6.1?","expected_section":"Getting_Started"}
{"id":5,"question":"How do I configure firewall rules for a security group?","expected_section":"Security_Groups"}
{"id":6,"question":"What Terraform resources are available for EnlightCloud?","expected_section":"Terraform"}
{"id":7,"question":"How do I set up IPAM and manage SDN networks?","expected_section":"IPAM"}
{"id":8,"question":"How do I deploy a patch to a group of VMs?","expected_section":"Patch_Management"}
{"id":9,"question":"What APIs are available for billing and cost management?","expected_section":"api"}
{"id":10,"question":"How do I reset my EnlightCloud password?","expected_section":"Login"}
{"id":11,"question":"What is the quota module and how do I request more resources?","expected_section":"Quota_Module"}
{"id":12,"question":"How does the IAM dashboard work and what permissions can I set?","expected_section":"IAM_Dashboard"}
{"id":13,"question":"How do I configure GPU VMs in EnlightCloud?","expected_section":"Cloud"}
{"id":14,"question":"What is the eNlightCLI and how do I use it?","expected_section":"eNlightCLI"}
{"id":15,"question":"How do I integrate EnlightCloud with Keycloak for SSO?","expected_section":"how_to"}
{"id":16,"question":"What is the workflow automation feature and how do I use it?","expected_section":"Cloud"}
{"id":17,"question":"How do I use the scheduler to create VMs at a specific time?","expected_section":"Cloud"}
{"id":18,"question":"How do I monitor resource usage in the reports section?","expected_section":"Cloud"}
{"id":19,"question":"What is the DBaaS feature and what databases are supported?","expected_section":"DB_as_a_service"}
{"id":20,"question":"How do I use the eNlight 360° Terraform provider to provision infrastructure?","expected_section":"Terraform"}
```

### Eval metrics
- **Retrieval Recall@5**: % of golden questions where the correct source doc is in top-5 results
- **Answer Faithfulness**: LLM-as-judge (score 1-5) — does the answer contradict the source?
- **Answer Relevance**: LLM-as-judge (score 1-5) — does the answer actually address the question?
- **Target**: Recall@5 > 80%, Faithfulness > 4.0/5, Relevance > 4.0/5

---

## 12. Environment Variables

```env
# LLM
OLLAMA_BASE_URL=http://ollama:11434
OLLAMA_MODEL=llama3.2:3b

# Qdrant
QDRANT_HOST=qdrant
QDRANT_PORT=6333
QDRANT_COLLECTION=enlightcloud_docs

# Redis
REDIS_URL=redis://redis:6379/0
SESSION_TTL_SECONDS=1800

# Embeddings
EMBED_MODEL=BAAI/bge-small-en-v1.5
EMBED_DEVICE=cpu

# Reranker
RERANKER_MODEL=cross-encoder/ms-marco-MiniLM-L-6-v2

# Retrieval
RETRIEVAL_TOP_K_VECTOR=20
RETRIEVAL_TOP_K_BM25=20
RETRIEVAL_TOP_K_RERANKED=5
RETRIEVAL_CONFIDENCE_THRESHOLD=0.3

# API
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=["https://docs.enlightcloud.com"]
LOG_LEVEL=INFO

# Widget
WIDGET_PRIMARY_COLOR=#0066CC
WIDGET_TITLE=Ask EnlightCloud
```

---

## 13. Development Phases

### Phase 1 — Data pipeline
**Goal**: clean corpus → Qdrant indexed, BM25 index built, ready for retrieval

Files to create:
- `ingestion/clean.py`
- `ingestion/chunk.py`
- `ingestion/embed.py`
- `ingestion/bm25_builder.py`
- `ingestion/pipeline.py`
- `ingestion/tests/test_clean.py`
- `ingestion/tests/test_chunk.py`

Done when: `python ingestion/pipeline.py` runs end-to-end, Qdrant has ~600 vectors,
BM25 index pickle exists, all tests pass.

### Phase 2 — RAG backend
**Goal**: FastAPI service with streaming `/chat`, synchronous `/search`, `/feedback` endpoints

Files to create:
- `backend/app/main.py`
- `backend/app/core/config.py`
- `backend/app/core/logging.py`
- `backend/app/core/lifespan.py`
- `backend/app/routes/chat.py`
- `backend/app/routes/search.py`
- `backend/app/routes/feedback.py`
- `backend/app/rag/retriever.py`
- `backend/app/rag/reranker.py`
- `backend/app/rag/llm_client.py`
- `backend/app/rag/prompt_builder.py`
- `backend/app/rag/guardrails.py`
- `backend/app/models/requests.py`
- `backend/app/models/responses.py`
- `backend/app/services/session.py`
- `backend/app/services/cache.py`
- All tests in `backend/tests/`
- `backend/Dockerfile`

Done when: `curl -N localhost:8000/chat` streams a correct answer with source cards,
all route tests pass, mypy clean.

### Phase 3 — Frontend widget
**Goal**: Embeddable React widget matching the UX spec in section 10

Files to create:
- All files under `widget/src/`
- `widget/public/widget-loader.js`
- `widget/vite.config.ts`
- `widget/package.json`
- `widget/tsconfig.json`

Done when: widget loads from one `<script>` tag, chat works end-to-end in the dev sandbox,
vitest passes, mobile layout correct.

### Phase 4 — Evaluation + tuning
**Goal**: Recall@5 > 80%, Faithfulness > 4.0, Relevance > 4.0

Files to create:
- `eval/golden_set.jsonl` (50 entries)
- `eval/run_eval.py`

Done when: eval script runs against live backend, metrics above threshold, any failing
questions tuned via chunking or prompt adjustments.

### Phase 5 — Containerisation + deployment
**Goal**: `docker compose up` starts the full stack, nginx serves the widget, all smoke tests pass

Files to create:
- `docker-compose.yml`
- `docker-compose.dev.yml`
- `nginx/nginx.conf`
- `prometheus/prometheus.yml`
- `scripts/reindex.sh`
- `scripts/smoke_test.sh`
- `.env.example`

Done when: `bash scripts/smoke_test.sh` exits 0 against the compose stack.

---

## 14. Coding Standards

### Python
- Python **3.11** minimum
- Type hints on every function signature — no bare `Any` without comment
- Pydantic v2 for all data models
- `async`/`await` throughout — no blocking calls in async context
- `structlog` for all logging — no `print()` statements
- Errors: raise typed exceptions (`class RetrievalError(Exception): ...`), catch at route level
- Every public function has a docstring (one-liner minimum)
- `ruff` and `mypy` must pass with zero errors before commit
- Tests: every new module gets a `tests/test_<module>.py`, min 80% coverage

### TypeScript / React
- TypeScript strict mode (`"strict": true` in tsconfig)
- No `any` types
- Functional components only, no class components
- Custom hooks for all stateful logic (no raw `useState` in components)
- Props always typed with explicit interfaces
- No direct DOM manipulation — use React refs where needed
- `vitest` for unit tests, `playwright` for E2E

### Git
- Branch naming: `phase-1/ingestion-pipeline`, `phase-2/chat-route`, etc.
- Commit messages: `feat:`, `fix:`, `test:`, `docs:`, `chore:` prefixes
- No secrets in git — `.env` is gitignored, use `.env.example`
- PRs must pass: ruff, mypy, pytest, vitest before merge

---

## 15. Operational Notes

### Re-indexing
Run `bash scripts/reindex.sh` whenever the docs site is updated. This:
1. Re-runs the ingestion pipeline against the latest corpus
2. Recreates the Qdrant collection (atomic swap, no downtime)
3. Rebuilds the BM25 pickle
4. Restarts the API service to reload the BM25 index

### Monitoring
- Grafana dashboard at `http://localhost:3000` (admin/admin)
- Key metrics: `rag_query_latency_seconds`, `rag_retrieval_score`, `rag_feedback_rating`
- Alert if p95 latency > 8s or error rate > 2%

### Hardware guidance
For Llama 3.2 3B, minimum recommended:
- GPU: any 4GB VRAM GPU (RTX 3060, T4, L4) for <2s response time
- CPU-only: 16-core + 32GB RAM — ~8-15s response, acceptable for low volume
- Storage: 20GB for models + index + logs

---

## 16. Out of Scope (Phase 2+)

These are explicitly deferred and should not be built in the current scope:
- Multi-language support (Hindi, regional)
- User authentication integration
- Analytics dashboard (top queries, satisfaction trends)
- Automatic re-indexing via webhook on docs deploy
- Multi-version docs support (v8/v9/latest separation)
- Human handoff / support ticket creation
- Persistent conversation history across sessions
- Rate limiting per user (IP-based rate limiting only, via nginx)
