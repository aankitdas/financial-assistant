# Delivery Roadmap (Goldman Sachs Ayco Alignment)

## Phase 1 — Foundation
- FastAPI backend with secure ingestion endpoints.
- Streamlit advisor UI for upload, chat, and reports.
- Docker Compose for reproducible local setup.

**Acceptance criteria**
- Upload document and retrieve from indexed chunks.
- End-to-end flow runs in one command.

## Phase 2 — RAG Core
- Chunking + vectorization + retrieval ranking.
- Open-source LLM generation using local free model.
- Prompt/result audit logging (JSONL).

**Acceptance criteria**
- Source-cited responses and deterministic retrieval output.
- Query and generation events logged for audit.

## Phase 3 — Advisor Workflows
- Portfolio summary generation.
- Risk note extraction and client email drafting templates.
- Scenario-based demo dataset for interview walkthrough.

**Acceptance criteria**
- One-click demo narrative for advisor workflow.
- Reusable templates for client-facing output.

## Phase 4 — Production Hardening
- Postgres + pgvector persistence and tenancy isolation.
- Authentication/authorization, PII masking, policy guardrails.
- Observability (latency, token usage, failure rates).

**Acceptance criteria**
- Security checklist + test artifacts.
- Deployment guide for AWS and Hugging Face Space.

## Feedback → Requirements Example
- Feedback: "Answers are verbose and not actionable."
- Requirement: add response contract: Summary / Risk Notes / Next Steps.
- Ticket split: prompt template update, UI formatting change, regression test.

## Hiring Manager Mapping
This project demonstrates: GenAI app integration, RAG pipeline design, full-stack delivery, prompt auditability, and advisor-focused UX—directly matching the role summary and required skills.
