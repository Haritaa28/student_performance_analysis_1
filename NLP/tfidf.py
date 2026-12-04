from sklearn.feature_extraction.text import TfidfVectorizer
def create_tfidf(text):
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform([text])
    print(vectorizer.get_feature_names_out())
    print(matrix.toarray())