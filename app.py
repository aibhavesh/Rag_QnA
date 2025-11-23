import streamlit as st
from rag_chain import ask_question

st.title("📄 RAG Document Q&A System")
st.write("Upload your PDF → Ingest → Ask Questions")

question = st.text_input("Ask a question about the document:")

if st.button("Get Answer"):
    if question.strip() != "":
        answer = ask_question(question)
        st.markdown("### **Answer:**")
        st.write(answer)
    else:
        st.error("Please enter a question.")
