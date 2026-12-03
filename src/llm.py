from langchain_groq import ChatGroq
from src.config import GROQ_API_KEY

model = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY,
    temperature=0.3
)
from src.schemas import CustomerQuery , IntentResult
structured_model = model.with_structured_output(CustomerQuery)  # for structre output, Support query ki Category, Priority, Sentiment aur Summary generate karega.


intent_model = model.with_structured_output(IntentResult)  # Query Support hai ya General, ye identify karega.