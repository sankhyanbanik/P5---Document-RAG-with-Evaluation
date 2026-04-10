import streamlit as st
from pipeline.document_processing import load_document, split_text, store_chunks_pgvector
from pipeline.hybrid_search import search_similarity
from pipeline.answer_generation import generate_answer

st.set_page_config(page_title="AI Book Assistant", page_icon=":books:")
st.title("AI Book Assistant :books:")
uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])
if uploaded_file:
    with st.spinner("Processing document..."):
        text = load_document(uploaded_file)
        print("Document loaded successfully")
        chunks = split_text(text)
        print("Document chunked successfully")
        print("Document storing starting into supabase")
        store_chunks_pgvector(chunks)
        print("Document stored successfully in supabase")
    st.success("✅ Document processed and stored!")
question = st.text_input("Ask a question about the document:")
if st.button("Search & Answer") and question:
    with st.spinner("Retrieving relevant chunks..."):
        top_chunks = search_similarity(question, top_k=5)
    with st.spinner("Generating answer with Gemini..."):
        answer = generate_answer(question, top_chunks)
    st.markdown("### 🧩 Answer")
    st.write(answer)
    st.markdown("---")
    st.markdown("### 🔍 Top Retrieved Chunks")
    for i, chunk in enumerate(top_chunks):
        st.markdown(f"**Chunk {i+1}:** {chunk[:500]}...")