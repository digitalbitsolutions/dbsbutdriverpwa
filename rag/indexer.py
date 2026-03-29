import os
import chromadb
from chromadb.utils import embedding_functions

# ==============================
# CONFIG
# ==============================

EMBED_MODEL = "nomic-embed-text"
OLLAMA_URL = "http://localhost:11434"

# 👉 BASE PATH ABSOLUTO (FIX WINDOWS)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

INCLUDE_DIRS = [
    os.path.join(BASE_DIR, "apps"),
    os.path.join(BASE_DIR, "packages"),
    os.path.join(BASE_DIR, "supabase"),
]

EXCLUDE_DIRS = [
    "node_modules",
    ".next",
    "dist",
    "build",
    ".git",
    "__pycache__"
]

ALLOWED_EXTENSIONS = (".ts", ".js", ".tsx", ".jsx", ".sql", ".md")

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# ==============================
# INIT CHROMA
# ==============================

embedding_function = embedding_functions.OllamaEmbeddingFunction(
    url=OLLAMA_URL,
    model_name=EMBED_MODEL
)

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="codebase",
    embedding_function=embedding_function
)

# ==============================
# HELPERS
# ==============================

def should_skip(path):
    return any(skip in path for skip in EXCLUDE_DIRS)


def read_files(base_dirs):
    docs = []

    for base_dir in base_dirs:
        print(f"🔎 Explorando: {base_dir}")

        if not os.path.exists(base_dir):
            print(f"⚠️ No existe: {base_dir}")
            continue

        for root, _, files in os.walk(base_dir):
            if should_skip(root):
                continue

            for file in files:
                if file.endswith(ALLOWED_EXTENSIONS):
                    path = os.path.join(root, file)

                    try:
                        with open(path, "r", encoding="utf-8") as f:
                            content = f.read()

                            if content.strip():
                                docs.append((path, content))

                    except Exception as e:
                        print(f"⚠️ Error leyendo {path}: {e}")

    return docs


def chunk_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    start = 0

    while start < len(text):
        end = start + size
        chunk = text[start:end]
        chunks.append(chunk)
        start += size - overlap

    return chunks


# ==============================
# INDEXER
# ==============================

def index_project():
    print("🚀 Iniciando indexación RAG...\n")

    print("📁 Directorios incluidos:")
    for d in INCLUDE_DIRS:
        print(f"   - {d}")

    print("\n🔍 Leyendo archivos...")
    docs = read_files(INCLUDE_DIRS)

    print(f"\n📂 Archivos encontrados: {len(docs)}")

    i = 0

    for path, content in docs:
        chunks = chunk_text(content)

        for chunk in chunks:
            try:
                collection.add(
                    documents=[chunk],
                    metadatas=[{"path": path}],
                    ids=[f"{path}_{i}"]
                )
                i += 1

            except Exception as e:
                print(f"⚠️ Error indexando chunk: {e}")

    print(f"\n✅ Indexación completa: {i} chunks")


# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    index_project()