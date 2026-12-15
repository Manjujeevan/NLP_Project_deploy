import streamlit as st

st.title("NLP Sentiment Analysis")

st.write("Enter your text below")

user_text = st.text_area("Enter a sentence")

if st.button("Predict Sentiment"):

    if user_text:
        st.write("Your input:", user_text)
    else:
        st.warning("Please enter some text")
