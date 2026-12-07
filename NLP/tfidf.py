from sklearn.feature_extraction.text import TfidfVectorizer
def create_tfidf(texts):
    if isinstance(texts, str):
        texts = [texts]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)
    print(vectorizer.get_feature_names_out())
    print(matrix.toarray())