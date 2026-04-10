from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()
google_api_key=os.getenv('GEMINI_API_KEY')

def generate_answer(question,content_chunks):
    context="\n\n".join(content_chunks)
    prompt=f"""
    context: {context}
    question: {question}
    """
    llm=ChatGoogleGenerativeAI(
        model='gemini-2.5-flash',
        api_key=google_api_key
    )

    response=llm.invoke(prompt)
    return response.content