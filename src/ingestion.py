from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter # it is use for chunki / text spliting

# Load all text files from data/raw folder
loader = DirectoryLoader(
    path="data/raw",
    glob="*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"}
)

documents = loader.load()

# Initialize text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

# Split documents into chunks
chunks = text_splitter.split_documents(documents)

# print("Total Documents:", len(documents))
# print("Total Chunks:", len(chunks))

# for i, chunk in enumerate(chunks):
#     print(f"\nChunk {i+1}:")
#     print(chunk.page_content)



# Display loaded documents
# print("Total Documents:", len(documents))

# for doc in documents:
#     print("\nContent:")
#     print(doc.page_content)

#     print("\nMetadata:")
#     print(doc.metadata)