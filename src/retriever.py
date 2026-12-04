
from src.vector_store import create_vector_store


# Load or create vector database
vector_store = create_vector_store()


# Create retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2}
)

print("Retriever initialized successfully!")
