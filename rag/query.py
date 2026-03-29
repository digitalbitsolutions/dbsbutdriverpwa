import chromadb
from chromadb.utils import embedding_functions

EMBED_MODEL = "nomic-embed-text"
OLLAMA_URL = "http://localhost:11434"

embedding_function = embedding_functions.OllamaEmbeddingFunction(
    url=OLLAMA_URL,
    model_name=EMBED_MODEL
)

client = chromadb.Client()
collection = client.get_or_create_collection(
    name="codebase",
    embedding_function=embedding_function
)

def query_code(question, n=5):
    results = collection.query(
        query_texts=[question],
        n_results=n
    )
    docs = results["documents"][0]
    meta = results["metadatas"][0]

    context = ""
    for d, m in zip(docs, meta):
        context += f"\n--- FILE: {m['path']} ---\n{d}\n"

    return context


if __name__ == "__main__":
    q = input("Query: ")
    print(query_code(q))
