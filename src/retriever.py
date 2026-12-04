from langchain_chroma import Chroma

from src.embeddings import embedding_model

# Load existing vector database
vector_store = Chroma(
    collection_name="customer_support",
    embedding_function=embedding_model,
    persist_directory="./data/chroma_db"
)

# Create retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2}
)

print("Retriever initialized successfully!")