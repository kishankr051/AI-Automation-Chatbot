import os
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# persistent vector DB
chroma_client = chromadb.PersistentClient(path="./vector_db")

collection = chroma_client.get_or_create_collection(name="company_docs")

folder = "company_data"

chunk_size = 300

for file in os.listdir(folder):

    path = os.path.join(folder, file)

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # split document into chunks
    chunks = [
        text[i:i+chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    for idx, chunk in enumerate(chunks):

        embedding = model.encode(chunk).tolist()

        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"{file}_{idx}"]
        )

print("Documents embedded with chunking successfully")