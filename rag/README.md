# RAG Setup (Local AI Dev System)

## 1. Install dependencies
pip install -r requirements.txt

## 2. Start Ollama
ollama serve

## 3. Pull embedding model
ollama pull nomic-embed-text

## 4. Index your project
python indexer.py

## 5. Query your code
python query.py

## 6. Integration
Use rag_prompt_builder.py to inject context into your AI agents

---

## Notes
- Optimized for 16GB RAM
- Avoid indexing node_modules
