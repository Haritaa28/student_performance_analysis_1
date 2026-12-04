from sklearn.feature_extraction.text import CountVectorizer
def create_bow(text):
    vectorizer = CountVectorizer()
    matrix = vectorizer.fit_transform([text])
    print(vectorizer.get_feature_names_out())
    print(matrix.toarray())