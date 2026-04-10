import os
from dotenv import load_dotenv
from supabase import create_client, Client
from supabase.client import ClientOptions
from supabase import Client
from langchain_huggingface import HuggingFaceEmbeddings
load_dotenv()
supabase_key=os.getenv('supabase_key')
supabase_url=os.getenv('supabase_url')
print(supabase_key,supabase_url)
supabase:Client=create_client(
    supabase_url=supabase_url,
    supabase_key=supabase_key,
    options=ClientOptions(
        postgrest_client_timeout=10,
        storage_client_timeout=10,
        schema="public"
    )
)
embedding=HuggingFaceEmbeddings(model='all-mpnet-base-v2')