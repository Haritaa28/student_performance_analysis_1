from gensim.models import Word2Vec
def train_model(sentences):
    model = Word2Vec(
        sentences,
        vector_size=100,
        window=5,
        min_count=1
    )
    return model