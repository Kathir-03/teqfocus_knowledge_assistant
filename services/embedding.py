from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

def embedding(chunks):
    chunks = [chunk["text"] for chunk in chunks]
    embedding = model.encode(chunks)
    return embedding

def query_embed(query):
    embedding = model.encode(query)
    return embedding