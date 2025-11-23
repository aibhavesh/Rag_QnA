import os
from dotenv import load_dotenv

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from groq import Groq

# Load .env variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load embeddings (same as ingest.py)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load your vector database
vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})


# -------------------- LLM CALL (Groq) --------------------

def call_groq(prompt):
    chat_completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return chat_completion.choices[0].message.content


# -------------------- MAIN RAG FUNCTION --------------------

def ask_question(question):
    # Retrieve relevant chunks
    docs = retriever.invoke(question)
    context = "\n\n".join([doc.page_content for doc in docs])

    # Build prompt with retrieved context
    prompt = f"""
Use ONLY the following context to answer the question.

CONTEXT:
{context}

QUESTION:
{question}

If the answer is not found, respond: "Not available in the document."
"""

    # Call LLM
    return call_groq(prompt)
