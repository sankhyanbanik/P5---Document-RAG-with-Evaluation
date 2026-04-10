from .config import embedding,supabase


def search_similarity(question,top_k=5):
    query_vector=embedding.embed_query(question)
    response=supabase.rpc(
        "match_chunks",{
            "query_embedding":query_vector,
            "match_count":top_k
        }
    ).execute()
    return [row['content'] for row in response.data]