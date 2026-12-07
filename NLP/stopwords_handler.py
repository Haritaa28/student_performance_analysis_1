from nltk.stem import PorterStemmer
from nltk.corpus import stopwords
def remove_stopwords(tokens):
    stop_words = set(stopwords.words('english'))
    filtered_sentence = []
    for w in tokens:
        if w.lower() not in stop_words:
            filtered_sentence.append(w)
    return filtered_sentence