# generator.py — Generate final answer using retrieved chunks

from langchain_ollama import ChatOllama
from retriver import RetrieverOnly

def generate_answer(question):
    retriever = RetrieverOnly()
    docs = retriever.get_chunks(question, k=3)

    # Combine all retrieved text
    context = "\n\n".join([d.page_content for d in docs])

    llm = ChatOllama(model="llama3:8b")

    prompt = f"""
You are a RAG assistant.
Use ONLY the following context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)
    return response.content


if __name__ == "__main__":
    question = "what is tumour about ?"
    answer = generate_answer(question)
    print("\nFinal Answer:\n", answer)
