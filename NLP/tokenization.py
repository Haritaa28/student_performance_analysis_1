from nltk.tokenize import word_tokenize
def tokenize_text(text):
    tokens = word_tokenize(text)
    print("Tokens:", tokens)
    return tokens