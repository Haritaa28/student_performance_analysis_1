import gensim.downloader as api
def get_word_embedding(word):
    model = api.load("glove-wiki-gigaword-50")
    if word in model:
        print(f"Vector for '{word}':")
        print(model[word])
    else:
        print("Word not found")
word = input("Enter a word: ")
get_word_embedding(word)