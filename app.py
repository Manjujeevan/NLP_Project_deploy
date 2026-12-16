
import streamlit as st
import joblib

# Load trained NLP model
model = joblib.load("nlp_sentiment_model.joblib")

# Application title
st.title("NLP Sentiment Analysis")

st.write("Enter your text below")

# User input
user_text = st.text_area("Enter a sentence")

# Prediction button
if st.button("Predict Sentiment"):

    if user_text.strip():

        # Predict sentiment
        prediction = model.predict([user_text])

        # Display result
        st.success(f"Sentiment: {prediction[0]}")

    else:
        st.warning("Please enter some text")
