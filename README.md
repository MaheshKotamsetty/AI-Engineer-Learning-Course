# AI Engineer Learning Course

Notes and hands-on practicals from learning AI engineering, starting from the fundamentals. Each practical is a small, runnable Python project that focuses on one idea.

The learning path has 10 topics with 15 concepts each, studied in order. It follows John Wernfeldt's (@john.wernfeldt) "How I'd learn Gen AI in 2027 if I started from zero".

## Roadmap

| # | Topic | Concepts |
|---|---|---|
| 01 | [Python & Backend](#01-python--backend) | 15 |
| 02 | [How LLMs Work](#02-how-llms-work) | 15 |
| 03 | [LLM APIs & Context](#03-llm-apis--context) | 15 |
| 04 | [RAG](#04-rag) | 15 |
| 05 | [AI Agents](#05-ai-agents) | 15 |
| 06 | [Agentic & Multi-Agent](#06-agentic--multi-agent) | 15 |
| 07 | [MCP](#07-mcp) | 15 |
| 08 | [Evals & Observability](#08-evals--observability) | 15 |
| 09 | [Security & Guardrails](#09-security--guardrails) | 15 |
| 10 | [Fine-tuning, Serving & Cloud](#10-fine-tuning-serving--cloud) | 15 |



## Concepts by topic

### 01 Python & Backend

1. Python
2. uv & Virtual Envs
3. async / await
4. Pydantic
5. SQL
6. PostgreSQL
7. REST APIs & JSON
8. FastAPI
9. SSE Streaming
10. Git & GitHub
11. Docker
12. Linux & Terminal
13. Row-Level Security
14. Quotas & Rate Limits
15. Idempotency Keys

### 02 How LLMs Work

1. Next-Token Prediction
2. Tokenization
3. Non-English Token Cost
4. Embeddings
5. Cosine Similarity
6. Bi- vs Cross-Encoders
7. Self-Attention
8. Transformer
9. KV Cache
10. Mixture of Experts
11. Temperature
12. Top-p & Top-k
13. SFT, RLHF & DPO
14. Hallucination
15. Precision & Recall

### 03 LLM APIs & Context

1. OpenAI SDK
2. Claude SDK
3. Streaming Responses
4. Structured Output
5. Tool Calling
6. Retries & Backoff
7. Prompt Caching
8. Token Cost Maths
9. LiteLLM Fallbacks
10. Ollama Local Models
11. Prompts & Few-Shot
12. Context Engineering
13. Token Budgeting
14. Lost in the Middle
15. Conversation Memory

### 04 RAG

1. PDF Parsing (PyMuPDF)
2. OCR for Scans
3. Chunking
4. Contextual Retrieval
5. Embedding Models
6. pgvector & HNSW
7. Index Freshness
8. BM25 Keyword Search
9. Hybrid Search + RRF
10. Cross-Encoder Reranking
11. Per-User Access Filters
12. Multilingual Search
13. Query Rewriting & HyDE
14. Grounding & Refusal
15. LangChain & LlamaIndex

### 05 AI Agents

1. Agent vs Workflow
2. The Agent Loop
3. Tool Design
4. Dynamic Tool Loading
5. Parallel Tool Calls
6. Step & Cost Limits
7. Agent Failure Modes
8. Compounding Errors
9. Reliability Controls
10. Step Logging
11. Checkpoint & Resume
12. Human-in-the-Loop
13. When to Split Agents
14. LangGraph
15. Postgres Checkpointer

### 06 Agentic & Multi-Agent

1. Autonomy Levels
2. Per-Action Approval
3. Gate, Router, Vote
4. Plans as Data
5. DAG Execution
6. Replanning
7. Reflection
8. Evaluator-Optimizer
9. Long-Running Agents
10. Progress Files & Memory
11. Manager vs Handoff
12. Merging Parallel Work
13. Guards Across Handoffs
14. Concurrency Safety
15. pass^k Reliability

### 07 MCP

1. Why MCP: N × M
2. Host, Client, Server
3. Tools
4. Resources
5. Prompts
6. stdio Transport
7. Streamable HTTP
8. OAuth & Token Checks
9. Build an MCP Server
10. MCP Client in an Agent
11. Tenant Scoping
12. Intent-Shaped Tools
13. Remote MCP Servers
14. Versioning & Publishing
15. Tool Poisoning

### 08 Evals & Observability

1. Golden Datasets
2. Deterministic Scoring
3. LLM-as-Judge
4. Judge Bias
5. Judge Calibration
6. Human Annotation
7. Significance Tests
8. Faithfulness & Recall
9. Evals in CI
10. OpenTelemetry Traces
11. Arize Phoenix
12. Ragas
13. DeepEval
14. Promptfoo
15. Experiment Tracking

### 09 Security & Guardrails

1. OWASP LLM Top 10
2. Prompt Injection
3. Indirect Injection
4. Lethal Trifecta
5. Tool Composition Risk
6. Excessive Agency
7. Least Privilege
8. Sandboxing & Egress
9. Human Approval Gates
10. Dual-LLM Pattern
11. PII in Traces
12. Presidio
13. Red Teaming
14. Attack Success Rate
15. EU AI Act

### 10 Fine-tuning, Serving & Cloud

1. When to Fine-tune
2. LoRA & QLoRA
3. PEFT
4. TRL
5. DPO & GRPO
6. Fine-tune vs Baselines
7. Prefill vs Decode
8. Quantization
9. KV Cache Paging
10. vLLM Serving
11. p95 Load Testing
12. Self-host vs API
13. Semantic Cache Trap
14. Azure AI Foundry
15. Azure AI Search
