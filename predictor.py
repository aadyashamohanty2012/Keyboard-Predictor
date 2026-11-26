import random
from collections import Counter, defaultdict
from pathlib import Path

BOOKS = {"alice": "books/alice.txt", "sherlock": "books/sherlock.txt"}
USE_TRIGRAMS = True

def load_words(path):
    text = (Path(_file_).parent / path).read_text(encoding= "utf-8").lower()
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    chars = [ch if ch.isalpha() or ch == "'" else " " for ch in text]
    words = []
    for word in "".join(chars).split():
        word = word.strip("'")
        if word:    
            words.append(word)
    return words

def build_bigrams(words):
    model= defaultdict(Counter)
    for current, following in zip(words, words)