import re
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^A-Za-z0-9\s]", "", text)
    print("Preprocessed:", text)
    return text