# ORCHESTRATION PLAN — LOCAL AI DEV AGENTS + RAG (PRODUCTION)

## 1. Objective
Set up a local AI development system with:
- Multi-agent orchestration (OpenCode)
- Local LLMs (Ollama)
- RAG (Retrieval Augmented Generation) over project code

---

## 2. System Architecture

OpenCode (Orchestrator)
        ↓
RAG Layer (Retriever)
        ↓
Vector DB (ChromaDB)
        ↓
Embeddings (Ollama - nomic-embed-text)
        ↓
Project Codebase

        ↓
Agents (Ollama runtime):
  - Backend (DeepSeek)
  - Frontend (Mistral)
  - Refactor (OpenHermes)
  - QA (Gemma)

---

## 3. Hardware Strategy (16GB RAM)

- Only 1 heavy model active at a time
- RAG runs lightweight (CPU-based)
- Avoid Docker + multiple models simultaneously

---

## 4. Models

LLM:
- deepseek-coder:6.7b (backend)
- mistral:7b (frontend)
- openhermes (refactor)
- gemma:2b (qa)

Embeddings:
- nomic-embed-text

---

## 5. RAG Components

### Vector DB
- ChromaDB (local, lightweight)

### Embeddings
- Ollama embeddings API

### Indexed Sources
- /apps
- /packages
- /supabase

Excluded:
- node_modules
- build
- logs

---

## 6. Folder Structure

/opencode
/rag
  /indexer.py
  /query.py
  /db

---

## 7. Indexing Process

- Read project files (.ts, .js, .sql, .md)
- Split into chunks
- Generate embeddings
- Store in ChromaDB

---

## 8. Retrieval Process

Before any agent execution:

1. Query vector DB
2. Retrieve top relevant code snippets
3. Inject into agent prompt as context

---

## 9. Agent Configuration (with RAG)

agents:
  backend:
    model: deepseek-coder
    uses_rag: true

  frontend:
    model: mistral
    uses_rag: true

  refactor:
    model: openhermes
    uses_rag: true

  qa:
    model: gemma
    uses_rag: true

---

## 10. Workflow with RAG

User request
    ↓
RAG query (context retrieval)
    ↓
Context injected into prompt
    ↓
Agent execution
    ↓
Refactor + QA validation

---

## 11. Performance Rules

- Use chunk size ~1000 chars
- Limit retrieval to top 3–5 docs
- Clear DB periodically if needed

---

## 12. Benefits

- Agents understand project context
- No hallucinated architecture
- Faster development cycles
- Reuse of existing code

---

## 13. Future Improvements

- Add logs indexing
- Add error-based retrieval
- Add CI/CD integration
- Upgrade RAM to 32GB

---

## 14. Final Outcome

- Fully local AI dev system
- Context-aware agents
- Modular architecture
- Production-ready workflow
