from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

DB_path = "chroma_db"

class RetrieverOnly:
    def __init__(self):
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        self.vectordb = Chroma(
            persist_directory=DB_path,
            embedding_function=embeddings
        )
        print("Chroma DB Loaded.")

    def get_chunks(self, query, k=3):
        retriever = self.vectordb.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )

        # NEW LC 0.2+ API
        docs = retriever.invoke(query)
        return docs


if __name__ == "__main__":
    retriever = RetrieverOnly()
    docs = retriever.get_chunks("what is tumour about?")
    
    for i, d in enumerate(docs):
        print(f"\n--- Chunk {i+1} ---\n")
        print(d.page_content[:400])
