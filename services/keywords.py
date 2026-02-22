import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Auto download if missing
try:
    stopwords.words("english")
except LookupError:
    nltk.download("stopwords")
    nltk.download("punkt")

def extract_keywords(text):
    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words("english"))

    filtered = [
        word for word in words
        if word.isalnum() and word not in stop_words
    ]

    return ", ".join(list(set(filtered))[:10])