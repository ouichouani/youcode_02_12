from langchain_ollama import models
from app.preprocessing.vector_store import load_chunks

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from langchain_ollama import ChatOllama


RAG_PROMPT_TEMPLATE  = """You are an agricultural irrigation assistant.
Answer the user's question using ONLY the provided context below.
If the answer is not in the context, say: "I don't have enough information in the provided guides to answer that."

Context:
{context}

Question:
{question}

Answer:"""


def get_retreaver(k:int= 4) : 
    """Load ChromaDB and return a Top-K retriever."""
    vector_store = load_chunks()
    return vector_store.as_retriever(search_kwsgs={'k' : k})

def doc_format(documensts) :
    """take the array of documents and return them as one string for the llm"""
    text = "\n\n".join(doc.page_content for doc in documensts)
    return text

def build_rag_chain(k:int = 4 , model_name: str = "llama3.2") :
    llm = ChatOllama(model_name)
    retreaver = get_retreaver(k)
    prompt= ChatPromptTemplate.from_template(RAG_PROMPT_TEMPLATE)

    chain = ({"context" : retreaver | doc_format , "question" : RunnablePassthrough() } 
            | prompt
            | llm
            | StrOutputParser()
            )
    return chain

def ask_question(questionc , k:int = 4) : 
    chain = build_rag_chain(k=k)
    return chain.invoke(questionc)