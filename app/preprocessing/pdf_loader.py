from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from pathlib import Path
import re
from langchain_text_splitters import RecursiveCharacterTextSplitter

def extract_text_from_pdf(file_path : str):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    
    loader = PyPDFLoader(str(path))
    documents = loader.load()
    return documents

def clean_pdf_text(text:str) : 
    if len(text) <= 0 :
        return ''

    # Remove non-printable / control characters (keep newlines and tabs for now)
    text = re.sub(r"[^\x20-\x7E\n\tÀ-ÿ]", " ", text)
    text = re.sub(r"[ \t]+" , " " , text)
    text = re.sub(r"\n{3,}" , "\n\n" , text)
    lines = [line.strip() for line in text.splitlines()]
    text = "\n".join(lines)
    return text.strip()

def clean_documents(documents) :
    cleaned_docs = []
    for doc in documents :
        cleaned_doc = clean_pdf_text(doc.page_content)
        if cleaned_doc : cleaned_docs.append(Document(page_content=cleaned_doc , metadata=doc.metadata))
    return cleaned_docs

def chunk_documents(documents:list[Document] , chunk_size:int , chunk_overlap:int):

    splitter = RecursiveCharacterTextSplitter(separators=["\n\n" , "\n" , " " ,"" ] , chunk_overlap=chunk_overlap , chunk_size=chunk_size)
    chunks = splitter.split_documents(documents=documents)

    for index , chunk in enumerate(chunks) : 
        source = chunk.metadata.get("source" , "unknown")
        print("source from chunk_docs function in pdf loader line 43 : " , source)
        chunk.metadata["source"] = Path(source).name
        chunk.metadata['index'] = index

    return chunks
    
