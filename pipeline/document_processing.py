import fitz
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .config import  embedding,supabase

def load_document(uploaded_file):
    path = r'C://Books//Natural Language Processing with Transformers Building Language Applications with Hugging Face by Lewis Tunstall  Leandro von Werra  Thomas Wolf.pdf'
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text+=page.get_text()+"\n"
    return text

def split_text(text):
    text_splitter=RecursiveCharacterTextSplitter(
        chunk_size=10000,
        chunk_overlap=2000
    )
    chunks=text_splitter.split_text(text)
    return chunks

def store_chunks_pgvector(chunks):
    for chunk in chunks:
        vector=embedding.embed_query(chunk)
        supabase.table('pdf_chunks').insert(
            {
                "content":chunk,
                "embedding":vector
            }
        ).execute()
    print("All chunks stored successfully")



