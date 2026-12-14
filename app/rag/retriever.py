import chromadb
from sentence_transformers import SentenceTransformer

# lazy model
model = None


def get_model():
    global model
    if model is None:
        model = SentenceTransformer("all-MiniLM-L6-v2")
    return model


# persistent database
chroma_client = chromadb.PersistentClient(path="./vector_db")

collection = chroma_client.get_or_create_collection(name="company_docs")


def retrieve_context(question):

    if collection.count() == 0:
        return ""

    model = get_model()

    query_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    docs = results["documents"][0]

    print("Retrieved docs:", docs)

    return "\n".join(docs)