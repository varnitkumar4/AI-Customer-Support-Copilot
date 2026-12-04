from langchain_huggingface import HuggingFaceEmbeddings

# Initialize embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Test embedding
text = "Refund takes 5 to 7 business days"

vector = embedding_model.embed_query(text)

#print("Vector:", vector)
print("Vector Dimensions:", len(vector))