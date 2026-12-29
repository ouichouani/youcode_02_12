
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_chroma import Chroma

DEFAULT_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_PERSIST_DIR = "./chroma_db"
DEFAULT_COLLECTION_NAME = "irrigation_docs"


def get_embedding_model(model_name:str = DEFAULT_EMBEDDING_MODEL) : 
    return HuggingFaceEmbeddings(model_name=model_name)

def save_chunks(chunks , saving_folder=DEFAULT_PERSIST_DIR , collection_name:str = DEFAULT_COLLECTION_NAME ) : 
    embeded_model = get_embedding_model()
    vector_store = Chroma.from_documents(
        documents=chunks ,
        embedding=embeded_model ,
        persist_directory=saving_folder , 
        collection_name=collection_name
    )
    return vector_store

def load_chunks(saving_folder=DEFAULT_PERSIST_DIR , collection_name:str = DEFAULT_COLLECTION_NAME) :
    embeded_model = get_embedding_model()
    return Chroma(
        embedding_function=embeded_model ,
        persist_directory=saving_folder , 
        collection_name=collection_name
    )

if __name__ == "__main__" :
    from pdf_loader import extract_text_from_pdf , clean_documents , chunk_documents
    FILE_PATH = "dataset/file1.pdf"
    DOCUMENTS = extract_text_from_pdf(FILE_PATH)
    CLEANED_DOCS = clean_documents(DOCUMENTS)
    CHUNKS = chunk_documents(CLEANED_DOCS , 500 , 50 )
    vector_store = save_chunks(CHUNKS)
    print(vector_store.similarity_search("How often should I irrigate?", k=3))

    