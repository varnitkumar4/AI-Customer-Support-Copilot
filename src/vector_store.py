
from langchain_chroma import Chroma

from src.ingestion import chunks
from src.embeddings import embedding_model


def create_vector_store():

    # Load or create ChromaDB collection
    vector_store = Chroma(
        collection_name="customer_support",
        embedding_function=embedding_model,
        persist_directory="./data/chroma_db"
    )

    # Build database only if collection is empty
    if vector_store._collection.count() == 0:

        print("Building ChromaDB for the first time...")

        vector_store.add_documents(chunks)

    else:
        print("Existing ChromaDB found. Skipping database creation.")

    print("Total Chunks Stored:", vector_store._collection.count())

    return vector_store


if __name__ == "__main__":
    create_vector_store()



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