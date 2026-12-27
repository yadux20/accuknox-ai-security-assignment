# AccuKnox — AI Security Engineer Trainee Assignment

**Candidate:** Yadunandan B C  
**Email:** yadunandanbc@gmail.com  
**GitHub:** https://github.com/yadux20  
**LinkedIn:** Yadunandan BC

---

## Documented Assumptions
- **External APIs & Schemas:** No live API endpoints or CSV files were attached with the prompt. Problem Statement 1 scripts use placeholder endpoints (`https://example.org/api/books`, `https://example.org/api/scores`) and standard schemas (`title`, `author`, `publication_year`; `name`, `score`; `name`, `email`).
- **Database & Security Hygiene:** Local SQLite (`sqlite3`) is used with parameterized queries (`?`) to prevent SQL injection, plus request timeouts and basic validation.
- **Dependencies:** Python 3.x standard library (`sqlite3`, `urllib`, `json`, `csv`) and `matplotlib` for Problem Statement 1 item 2.
- **Outputs:** Sample execution outputs and the generated bar chart are stored under `outputs/`.

---

## Problem Statement 1 — Python & Database Foundations

1. **API Data Retrieval and Storage (`ps1_books_sqlite.py`)**  
   Fetches a JSON list of books from an external REST API, creates a local SQLite table (`books`), inserts rows using parameterized queries, and prints the stored records.
2. **Data Processing and Visualization (`ps1_scores_chart.py`)**  
   Fetches student test scores from an API, calculates the average score, and saves a bar chart with an average reference line to `outputs/student_scores.png`.
3. **CSV Data Import to SQLite (`ps1_users_csv.py`)**  
   Reads user records (`name`, `email`) from a CSV file, normalizes values, and inserts them into SQLite with `UNIQUE` email constraints and `INSERT OR IGNORE`.
4. **Most Complex Python Code Link**  
   - **YouTube Copilot (FastAPI + LangChain + RAG):** https://github.com/yadux20/Youtube_Copilot  
   - **GitHub Profile:** https://github.com/yadux20
5. **Most Complex Database Code Link**  
   *Note:* I do not currently have a standalone complex database repository to link. My database work in personal projects and at IndusVision has focused on application-level relational/SQLite storage and retrieval/metadata layers rather than heavy standalone DB engineering (such as complex stored procedures or migrations).

---

## Problem Statement 2 — AI, LLM Architecture & Vector Databases

### 1. Self-Ratings (A / B / C)
*A = can code independently | B = can code under supervision | C = little or no understanding*

| Domain | Rating | Rationale |
| :--- | :---: | :--- |
| **Machine Learning (ML)** | **A** | End-to-end scoping, feature engineering, training, evaluation, and monitoring across industrial POCs. |
| **Deep Learning** | **A** | Detection, segmentation, tracking, OCR, and anomaly detection pipelines in PyTorch with latency/throughput optimization. |
| **AI (Applied Systems)** | **A** | Integrating CV and LLM workflows into FastAPI services, Docker containers, and production monitoring pipelines. |
| **LLM** | **B** | Strong hands-on RAG, chunking, conversational memory, caching, and prompt engineering; still deepening low-level fine-tuning and red-teaming internals. |

### 2. High-Level Architecture of an LLM-Based Chatbot
1. **Ingress & Identity Layer:** API gateway, TLS, authentication/RBAC, rate limiting, and strict request schema validation.
2. **Guardrails & Policy Layer:** Prompt-injection screening, PII redaction, topic/allowlist enforcement, and egress DLP checks.
3. **Context & Retrieval Layer (RAG):** Query rewriting, tenant-scoped vector/hybrid search, metadata ACL filtering, and citation grounding.
4. **Orchestration & Memory:** Session state store, token-budgeted context assembly, and least-privilege tool/agent execution sandboxes with timeouts.
5. **Model Serving Layer:** Inference routing (vLLM/Triton/hosted APIs), tenant-isolated caching, and fallback models.
6. **Observability & Audit:** Structured traces, latency/cost metrics, hallucination/refusal evaluations, and immutable security audit logs.

### 3. Vector Databases & Selection
A **vector database** indexes high-dimensional embeddings using Approximate Nearest Neighbor (ANN) algorithms (such as HNSW or IVF-PQ) alongside scalar metadata filters to support low-latency semantic similarity search.

- **Hypothetical Problem:** A multi-tenant **AI Security & Incident Runbook Copilot** (~5M–20M chunks across enterprise customers) requiring strict **tenant/ACL isolation**, hybrid lexical + dense retrieval, and fast incremental upserts as CVEs and SOPs update.
- **Selection:** **Qdrant** (for a dedicated vector service) or **pgvector** (if compliance mandates keeping everything inside an existing audited PostgreSQL database).
- **Why:** Enforces metadata/ACL filtering to prevent cross-tenant leakage, supports hybrid search so exact CVE IDs and error codes match alongside semantic queries, and offers quantization to control memory footprint.

---

## Problem Statement 3 — Project I'm Proud Of

- **Project Link:** https://github.com/yadux20/Youtube_Copilot
- **Why It's Hard (3 Lines):**
  1. Aligning noisy, unpunctuated video transcripts to exact timestamps while keeping retrieved chunks semantically coherent without losing cross-segment context.
  2. Balancing conversational memory and hybrid retrieval latency against LLM context limits so repeat queries stay fast (~5.9s down to ~2.6s via caching) without serving stale or leaked session state.
  3. Coordinating a Manifest V3 Chrome extension, async FastAPI backend, and external transcript/embedding failure modes under strict timeout and CORS constraints.
