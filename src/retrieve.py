def search(index, query_embedding, top_k):
    D, I = index.search(query_embedding, top_k)
    return D, I
