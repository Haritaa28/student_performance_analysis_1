from sentence_transformers import SentenceTransformer
def get_embeddings(sentences):
    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )
    embeddings = model.encode(sentences)
    return embeddings