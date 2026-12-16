
import streamlit as st
import joblib
import re
import string
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download NLTK resources
@st.cache_resource
def download_nltk_data():
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)
    nltk.download("stopwords", quiet=True)
    nltk.download("wordnet", quiet=True)
    nltk.download("omw-1.4", quiet=True)

download_nltk_data()

# Initialize preprocessing objects
stop_words = set(stopwords.words("english"))

important_negations = {"no", "not", "nor", "never"}
stop_words = stop_words - important_negations

lemmatizer = WordNetLemmatizer()

# Text cleaning function
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"\S+@\S+", " ", text)
    text = re.sub(r"\d+", " ", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\s+", " ", text).strip()

    return text

# Text preprocessing function
def preprocess_text(text):

    text = clean_text(text)

    tokens = word_tokenize(text)

    tokens = [
        w for w in tokens
        if w not in stop_words
    ]

    tokens = [
        lemmatizer.lemmatize(w)
        for w in tokens
    ]

    return " ".join(tokens)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("nlp_sentiment_model.joblib")

model = load_model()

# Streamlit application
st.title("NLP Sentiment Analysis")

st.write("Enter your review below")

user_text = st.text_area("Enter your sentence")

if st.button("Predict Sentiment"):

    if user_text.strip():

        prediction = model.predict([user_text])

        st.success(
            f"Predicted Sentiment: {prediction[0]}"
        )

    else:
        st.warning("Please enter some text")

