# app.py
import streamlit as st
from generator import generate_answer

def main():
    st.title("🧬 Biotechnology RAG Assistant")
    question = st.text_input("Ask a question")
    if st.button("Submit"):
        with st.spinner("Thinking..."):
            answer = generate_answer(question)
        st.write("### Answer:")
        st.write(answer)  # <- only here we call Streamlit

if __name__ == "__main__":
    main()
