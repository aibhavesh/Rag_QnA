📘 RAG Document Q&A System

A simple and powerful PDF Question-Answering App built using:

LangChain

HuggingFace Embeddings

ChromaDB Vector Store

Groq LLaMA-3 API

Streamlit Web Interface

This project allows users to upload a PDF, ingest it, generate embeddings, store them in Chroma DB, and ask questions using a Retrieval-Augmented Generation (RAG) pipeline.

🚀 Features
✅ PDF Upload

Upload any PDF document into the system.

✅ Automatic Text Splitting

Large documents are broken into chunks for efficient vector search.

✅ Embeddings via HuggingFace

Uses:

sentence-transformers/all-MiniLM-L6-v2

✅ Vector Database using ChromaDB

Stores document chunks permanently and retrieves top-k relevant chunks.

✅ Groq LLaMA-3 API for Answering

Super-fast inference with:

llama3-8b-8192

✅ Streamlit Web UI

Clean, easy, and interactive UI.

🧠 Architecture
        PDF Upload
             ↓
     Text Extraction (PyPDF)
             ↓
  Chunking (RecursiveCharacterTextSplitter)
             ↓
 Embeddings (HF Sentence Transformer)
             ↓
 Vector Store (ChromaDB)
             ↓
 Retriever (Top-k chunks)
             ↓
 LLM (Groq LLaMA-3)
             ↓
      Final Answer

📁 Project Structure
📦 RAG-Document-QA-System
 ┣ 📂 chroma_db/                 # Auto-generated vector DB (ignored in git)
 ┣ 📂 data/                      # Store sample PDFs
 ┣ 📜 ingest.py                  # Script to load + split + embed PDF
 ┣ 📜 rag_chain.py               # RAG pipeline using Chroma + Groq LLM
 ┣ 📜 app.py                     # Streamlit UI
 ┣ 📜 requirements.txt           # Dependencies
 ┣ 📜 .env                       # API keys (ignored in Git)
 ┣ 📜 .gitignore                 # Clean repo rules
 ┗ 📜 README.md                  # Project documentation

🔧 Installation & Setup
1️⃣ Clone the repo
git clone https://github.com/YOUR-USERNAME/rag-document-qa-system.git
cd rag-document-qa-system

2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

🔑 Environment Variables

Create a .env file:

GROQ_API_KEY=your_groq_api_key


Get your key here:
👉 https://console.groq.com/keys

📥 Ingest Your PDF

Place your PDF inside data/ folder.
Then run:

python ingest.py


This will:

Read PDF

Split text

Generate embeddings

Save vectors in chroma_db/

💬 Run the Streamlit App
streamlit run app.py


Your browser will open with:

👉 Upload → Ingest → Ask Questions

🧪 Example Questions

Try:

“What is the candidate's experience?”

“Explain the key points from page 3.”

“What skills are listed in the resume?”

“Summarize the document in 5 bullet points.”

🛑 Common Issues
❌ "No module named groq"

Install Groq again:

pip install groq

❌ Streamlit not running virtual environment

Run with full path:

venv\Scripts\python.exe -m streamlit run app.py
