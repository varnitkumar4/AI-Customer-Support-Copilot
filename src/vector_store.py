from langchain_chroma import Chroma

from src.ingestion import chunks
from src.embeddings import embedding_model

# Delete existing collection before rebuilding
Chroma(
    collection_name="customer_support",
    embedding_function=embedding_model,
    persist_directory="./data/chroma_db"
).delete_collection()

# Create vector database
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    collection_name="customer_support",
    persist_directory="./data/chroma_db"
)

print("Total Chunks Stored:", vector_store._collection.count())


# # Test semantic search
# query = "How many days does a customer have to return a product?"

# results = vector_store.similarity_search(
#     query=query,
#     k=2
# )

# # Create retriever
# retriever = vector_store.as_retriever(
#     search_type="similarity",
#     search_kwargs={"k": 2}
# )

# Test retriever
# query = "How long does a refund take?"

# results = retriever.invoke(query)

# print("\nRetriever Results:")

# for result in results:
#     print("\nContent:", result.page_content)
#     print("Source:", result.metadata["source"])

# print("\nSearch Results:")

# for result in results:
#     print("\nContent:", result.page_content)
#     print("Metadata:", result.metadata)