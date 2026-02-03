from langchain.embeddings.openai import OpenAIEmbeddings
from app.services.vector_store_service import store_vectors

embeddings = OpenAIEmbeddings()

async def generate_embeddings(text_chunks):
    vectors = embeddings.embed_documents(text_chunks)
    await store_vectors(vectors, text_chunks)
