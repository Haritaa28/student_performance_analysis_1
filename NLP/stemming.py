from nltk.stem import PorterStemmer
def stem_words(tokens):
    stemmer = PorterStemmer()
    stemmed_words = []
    for word in tokens:
        result = stemmer.stem(word)
        stemmed_words.append(result)
    return stemmed_words