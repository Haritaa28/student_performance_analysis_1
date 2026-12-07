from sklearn.feature_extraction.text import CountVectorizer
def create_bow(texts):
    if isinstance(texts, str):
        texts = [texts]
    vectorizer = CountVectorizer()
    matrix = vectorizer.fit_transform(texts)
    print(vectorizer.get_feature_names_out())
    print(matrix.toarray())