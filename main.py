from src.loader import load_documents
from src.chunker import chunk_text
from src.config import CHUNK_SIZE, OVERLAP
from src.embedder import embed_text
from src.vector_store import build_index
from src.generator import generate_answer


if __name__ == "__main__":
    docs = load_documents("data")

    all_chunks = []
    for doc in docs:
        chunks = chunk_text(doc, CHUNK_SIZE, OVERLAP)
        all_chunks.extend(chunks)

    print(f"Total chunks: {len(all_chunks)}")

    print("\nGenerating embeddings...")
    embeddings = []
    for chunk in all_chunks:
        emb = embed_text(chunk)
        embeddings.append(emb)

    print("Embeddings generated.")

    print("\nBuilding FAISS index...")
    index = build_index(embeddings)

    print(f"Index contains {index.ntotal} vectors.")
import numpy as np

THRESHOLD = 1.3  # temporary value, tune later

query = input("\nEnter your query: ")

query_embedding = embed_text(query)
query_vector = np.array([query_embedding]).astype("float32")

D, I = index.search(query_vector, 3)

best_distance = D[0][0]

if best_distance > THRESHOLD:
    print("\nI don't know based on the provided knowledge base.")
else:
    #print("\nTop relevant chunks:\n")
    relevant_chunks = [all_chunks[idx] for idx in I[0]]

    print("\nGenerating grounded answer...\n")
    answer = generate_answer(query, relevant_chunks)

    print("Answer:\n")
    print(answer)
