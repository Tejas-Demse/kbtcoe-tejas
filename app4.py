import streamlit as st

st.title("chatbot")

Q = st.text_input("Enter your question")

if st.button("Ask"):
    st.write("java is interpreted language: ", Q)