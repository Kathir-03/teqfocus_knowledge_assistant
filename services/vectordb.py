import chromadb

client = chromadb.Client()

try:
    client.delete_collection("testing")
except Exception:
    pass

collection = client.create_collection(name="testing")

def store_embeddings(chunks,embedding):
    documents = [chunk["text"] for chunk in chunks]
    ids = [str(chunk["chunk_id"]) for chunk in chunks]
    metadata = [{"source":chunk["source"]} for chunk in chunks]
    collection.add(
        ids = ids,
        embeddings = embedding.tolist(),
        metadatas = metadata,
        documents = documents
    )

    return collection

def get_collection():
    return collection