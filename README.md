# 🤝 AI Customer Support & Resolution Copilot

An AI-powered customer support assistant built using **LangChain, Groq LLM, Retrieval-Augmented Generation (RAG), ChromaDB, Hugging Face Embeddings, and Streamlit**.

The application helps customers get quick, context-aware answers to common support questions using company policy documents. It also classifies customer queries, identifies priority and sentiment, and handles follow-up questions using conversation history.

## 🌐 Live Demo

**Try the application:** [AI Customer Support Copilot](https://ai-customer-support-copilot-arundnp5rgpz28zxexgeh7.streamlit.app/)

**GitHub Repository:** [AI Customer Support & Resolution Copilot](https://github.com/varnitkumar4/AI-Customer-Support-Copilot)

## 🚀 Key Features

- **AI-Powered Chatbot:** Interactive customer support chatbot using Groq LLM.
- **Intent Classification:** Identifies whether a query is related to customer support or general conversation.
- **Structured Output:** Uses Pydantic schemas to classify customer queries.
- **Priority Detection:** Classifies customer queries as High, Medium, or Low priority.
- **Sentiment Analysis:** Identifies Positive, Neutral, and Negative customer sentiment.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from company policy documents.
- **Conversation-Aware RAG:** Understands follow-up questions using previous conversation history.
- **Vector Search:** Uses ChromaDB for storing and retrieving document embeddings.
- **Quick FAQ Suggestions:** Provides clickable frequently asked questions.
- **Customer Query Analysis:** Displays category, priority, sentiment, summary, and recommended action.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and user interface |
| LangChain | LLM orchestration and RAG pipeline |
| Groq | LLM inference |
| GPT-OSS-120B | Language model |
| Hugging Face | Embedding model |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| Pydantic | Structured output validation |

### Embedding Model

`sentence-transformers/all-MiniLM-L6-v2`

- Embedding dimensions: **384**
- Used for generating vector representations of policy documents and queries.

## 🧠 Project Architecture

1. User enters a question through the Streamlit interface.
2. Intent classification determines whether the query is a support or general query.
3. Support queries are analyzed for category, priority, sentiment, and recommended action.
4. The question rewriter uses previous conversation history to convert follow-up questions into standalone questions.
5. ChromaDB retrieves relevant policy document chunks.
6. Retrieved context is passed to the Groq LLM.
7. The assistant generates a context-aware response.
8. The response is displayed in the Streamlit chat interface.

## 📁 Project Structure

```text
AI-Customer-Support-Copilot/
│
├── data/
│   ├── raw/
│   │   ├── refund_policy.txt
│   │   ├── return_policy.txt
│   │   ├── shipping_policy.txt
│   │   └── warranty_policy.txt
│   │
│   ├── processed/
│   └── chroma_db/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── llm.py
│   ├── schemas.py
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── rag.py
│
├── tests/
│   ├── test_intent.py
│   └── test_structured_output.py
│
├── app.py
├── requirements.txt
├── runtime.txt
├── .env.example
└── .gitignore
```

*Note: `data/chroma_db/` is generated locally and is excluded from Git.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/varnitkumar4/AI-Customer-Support-Copilot.git

cd AI-Customer-Support-Copilot
```

### 2. Create a virtual environment

```bash
python -m venv AIProjvenv
```

Activate it on Windows:

```bash
AIProjvenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or API keys to GitHub.

### 5. Build the vector database

Run:

```bash
python -m src.vector_store
```

This loads the policy documents, splits them into chunks, generates embeddings, and stores them in ChromaDB.

The application also initializes the vector database automatically when the collection is empty.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 💬 Sample Conversations

**Example 1: Refund Query**

User:

> How long does a refund take after approval?

Assistant:

> After approval, refunds are generally processed within 5 to 7 business days.

**Example 2: Follow-up Question**

User:

> What if it gets delayed?

Assistant:

> If a refund is delayed, please contact customer support and provide your order ID.

## 🔒 Current Limitations

- Live order tracking is not connected.
- No real payment processing or refund execution is implemented.
- Responses are limited to the information available in the policy knowledge base.
- The application uses sample customer support policies for demonstration.

## 🔮 Future Improvements

- Integration with real order management systems.
- Live order tracking.
- Automated ticket creation and resolution workflows.
- Payment and refund system integration.
- Source document citations in responses.
- Advanced analytics dashboard.
- Human agent escalation.

## 👨‍💻 Author

**Varnit Kumar**

GitHub: [@varnitkumar4](https://github.com/varnitkumar4)

---

⭐ If you find this project useful, consider giving the repository a star!