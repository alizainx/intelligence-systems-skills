---
name: hybrid-bm25-hnsw-rag-reranking
id: ISS-118
token_budget: 800
chain_with: [structured-grammar-constrained-decoding, zero-injection-context-parsers, sql-query-planner-acid]
description: "Production Retrieval-Augmented Generation (RAG): AST/semantic chunking, Hybrid BM25 + Dense HNSW retrieval, Reciprocal Rank Fusion (RRF), and Cross-Encoder reranking."
---
# `hybrid-bm25-hnsw-rag-reranking` (ISS-118)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Production Retrieval-Augmented Generation (RAG): AST/semantic chunking, Hybrid BM25 + Dense HNSW retrieval, Reciprocal Rank Fusion (RRF), and Cross-Encoder reranking.
- **Chain (`chain_with`)**: `structured-grammar-constrained-decoding` (ISS-119) -> `zero-injection-context-parsers` (ISS-093) -> `sql-query-planner-acid` (ISS-030) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Cormack Reciprocal-Rank-Fusion & Grounded-Citation Law: Combine lexical exact-match (`BM25` for identifiers, error codes, SKUs) and dense semantic embeddings (`HNSW` cosine/IP) via Reciprocal Rank Fusion ($\text{RRF}(d) = \sum_{m} \frac{1}{k + \text{rank}_m(d)}$, $k=60$), rerank the top-50 candidates with a Cross-Encoder, and require inline span citations (`[doc_id:chunk_id]`) for every generated claim.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Chunk source code by AST symbol boundaries (functions/classes with parent module context headers) and prose documents by section hierarchy (`256-512` tokens with `10-15%` overlap).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. L2-normalize dense embedding vectors (`v / max(||v||_2, 1e-12)`) at both index and query time so inner-product search equals exact cosine similarity.
2. Enforce tenant/ACL metadata pre-filtering INSIDE the HNSW/BM25 index traversal — never post-filter top-$K$ results (which starves authorized results and risks cross-tenant data leakage).
3. Defend against Indirect Prompt Injection inside retrieved documents by wrapping retrieved chunks in untrusted data delimiters and verifying tool-call arguments against user intent.
4. Evaluate retrieval and generation separately using `Recall@K`, `NDCG@10`, `MRR`, Context Precision, and Faithfulness (hallucination rate).
5. Cache embeddings and reranker scores by content hash (`SHA-256(chunk_text + model_id)`).

## 5. Verification Gate
- `python3 -c 'import math; ...'`
