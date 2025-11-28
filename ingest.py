# ✅ 3. ingest.py — Load documents → Split → Embed → Store in Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama  import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
import os

Data_Path = 'Data/'
DB_path = 'chroma_db'

def load_documents():
    documents = []
    for file in os.listdir(Data_Path):
        if file.endswith('.pdf'):
            loader = PyPDFLoader(os.path.join(Data_Path,file))
            documents.extend(loader.load())
            print(f'Loaded {len(documents)} pages')

    return documents 


def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=512,
        chunk_overlap=150
    )
    chunks = splitter.split_documents(docs)
    print(f"Split into {len(chunks)} chunks.")
    return chunks

def create_embeddings(chunks):
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory= DB_path
    )
    vectordb.persist()
    print("Chroma DB created.")
    return vectordb

if __name__ == "__main__":
    docs = load_documents()
    chunks = split_documents(docs)
    create_embeddings(chunks)
