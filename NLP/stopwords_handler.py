def remove_stopwords(text):
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import word_tokenize
    stop_words = set(stopwords.words('english'))
    words = word_tokenize(text)
    filtered_sentence = []
    for w in words:
        if w.lower() not in stop_words:
            filtered_sentence.append(w)
    return remove_stopwords