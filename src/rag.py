from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.messages import SystemMessage, HumanMessage

from src.llm import model
from src.retriever import retriever


# Create prompt template
prompt = ChatPromptTemplate.from_template("""
You are a professional customer support assistant.

Answer the question using only the provided context.

If the answer is not available in the context,
politely say that you don't have enough information.

Do not make up any information.

Context:
{context}

Question:
{question}

Answer:
""")

# Create question rewriting prompt
rewrite_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a question rewriting assistant.

        Your task is to rewrite the latest user question
        into a standalone question using the conversation history.

        Rules:
        1. Understand the context from chat history.
        2. Resolve pronouns like it, they, this, that.
        3. Do not answer the question.
        4. If the latest question is already clear,
           return it without changing its meaning.
        5. Return only the rewritten question.
        """
    ),
    (
        "human",
        """
        Conversation History:
        {chat_history}

        Latest Question:
        {question}
        """
    )
])

# Create question rewriting chain
question_rewriter = (
    rewrite_prompt| model| StrOutputParser()
)

# Format retrieved documents
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# Create RAG chain
# Create conversation-aware RAG chain
rag_chain = (
    {
        "context": (
            question_rewriter| retriever | format_docs),
        "question": lambda x: x["question"]
    }| prompt| model
    | StrOutputParser()
)




# Test RAG chain
# response = rag_chain.invoke(
#     "How long does a refund take after approval"
# )

# print("\nRAG Response:")
# print(response)