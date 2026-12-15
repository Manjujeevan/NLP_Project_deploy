
import streamlit as st
import joblib

model = joblib.load("nlp_sentiment_model.joblib")

st.title("NLP Sentiment Analysis")

text = st.text_area("Enter your sentence")

if st.button("Predict"):

    if text:
        prediction = model.predict([text])

        st.success(f"Sentiment: {prediction[0]}")



import streamlit as st

st.title("NLP Sentiment Analysis")

st.write("Enter your text below")

user_text = st.text_area("Enter a sentence")

if st.button("Predict Sentiment"):

    if user_text:
        st.write("Your input:", user_text)
    else:
        st.warning("Please enter some text")
