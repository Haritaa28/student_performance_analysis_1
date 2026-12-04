import nltk
from nltk.stem import WordNetLemmatizer
def lemmatize_words(tokens):
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = []
    for word in tokens:
        lemmatized_words.append(
            lemmatizer.lemmatize(word)
        )
    return lemmatized_words