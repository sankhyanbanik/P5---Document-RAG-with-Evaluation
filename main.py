from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List,Optional
import os,uuid
from supabase import create_client
from pipeline.config import supabase, embedding 
from pipeline.answer_generation import generate_answer
from pipeline.hybrid_search import search_similarity
from pipeline.evaluation import evaluate_rag_with_raga 
import pipeline 
from pipeline.document_processing import load_document,split_text,store_chunks_pgvector

app = FastAPI()

@app.get("/")
async def read_root():
    return {"status": "ok"}

@app.post("/upload/")
async def upload_file(file: bytes, filename: str):
    pipeline.document_processing.load_document(file)
    pipeline.document_processing.split_text(file)
    pipeline.document_processing.store_chunks_pgvector(file)
    return {"filename": filename, "status": "file processed and stored"}    

class QuestionRequest(BaseModel):
    question: str
    top_k: Optional[int] = 5
@app.post("/ask/")
async def ask_question(request: QuestionRequest):
    chunks=search_similarity(request.question,request.top_k)
    answer=generate_answer(request.question,chunks)
    return {"question": request.question, "answer": answer} 


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)









