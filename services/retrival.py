from services.embedding import query_embed
from services.vectordb import get_collection

def retrive_chunks(query):
    query_embedding = query_embed(query)
    collection = get_collection()
    
    results = collection.query(
        query_embeddings = [query_embedding.tolist()],
        n_results = 3
    )
    
    
    return results