# Financial RAG Assistant - README

This project is a simple Retrieval-Augmented Generation (RAG) Proof of Concept built using Python and LangChain.

# Python Version..........

This project uses:

Python 3.10

Make sure it is installed on your system.

# Financial_rag/
│
├── venv/                # Virtual environment
├── data/                # PDF files
├── embeddings/          # Vector database
├── app.py               # Main RAG script
├── requirements.txt     # Dependencies
└── README.md 
# Setup Instructions
CREATE VIRTUAL ENVIRONMENT..
cd C:\Users\Soumendra\Financial_rag
py -3.10 -m venv venv

# 2️⃣ Activate Virtual Environment
venv\Scripts\activate
# 3️⃣ Install Dependencies 
pip install -r requirements.txt

# 📥 Add Your PDF Files
# Place all your documents inside:
data/

# ▶️ Run the RAG Application
python app.py

This App will:
1> read Pdf
2> Genarate Embedding
3>Store them in vector DB
4>Answer Ques using RAG.

# How RAG Works in This Project

1.Load PDFs

2.Split text into chunks

3.Convert text into embeddings

4.Store embeddings in vector DB (Chroma)

5.When user asks a question:

    Search relevant chunks

    Feed context + question to LLM

    Generate an accurate answer

# Dependencies

LangChain

ChromaDB

PyPDF

OpenAI/Groq/Ollama (Choose any LLM)

Python-dotenv

# Environment Variables

Create a .env file to store API keys:
OPENAI_API_KEY=your_key_here