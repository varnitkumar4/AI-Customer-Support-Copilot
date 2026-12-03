from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import streamlit as st
from src.llm import model , structured_model , intent_model
from src.router import needs_classification

st.set_page_config(
    page_title="AI Customer Support Copilot", page_icon="🤝", layout="centered"
)

st.title("AI Customer Support Copilot")
st.caption("Your AI-powered customer support assistant")

# Initialize chat history
if "messages" not in st.session_state:  # stramlit ka inbult feature hai , Iska use hum user ka data temporarily store karne ke liye karte hain.
    st.session_state.messages = []

# Display previous messages
# Ye code Streamlit Chat UI mein previous conversation (chat history) display karne ke liye
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input(
    "How can I help you today?"
)  # Ye chatbot ke bottom mein ek input box create karta hai.

if user_input:

    # Customer query classification
    classification = None
    try:
        intent = intent_model.invoke([
            SystemMessage(content="""
                You are an intent classification system.
                Classify customer support queries as Support.
                Classify greetings and general conversations as General.
                Never answer the user's query.
            """),
            HumanMessage(content=user_input)
        ])
        print("Detected Intent:", intent.intent)
        if intent.intent == "Support":
         classification = structured_model.invoke(user_input)

    except Exception as e:
     print(f"Classification Error: {e}")


    st.session_state.messages.append({"role": "user", "content": user_input})

    chat_history = []

    for message in st.session_state.messages[-11:-1]:  # 10 message jayega tako token kam kharch ho

        if message["role"] == "user":
            chat_history.append(HumanMessage(content=message["content"]))

        else:
            chat_history.append(AIMessage(content=message["content"]))

    with st.chat_message("user"):  # UI pe show karega
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:  # try use kar rhe hai taki code crash hone pe kuch message jaye
                response = model.invoke(
                    [
                        SystemMessage(content="""
                    You are a professional customer support assistant.

                    Follow these rules:
                    1. Give short and clear answers.
                    2. Keep answers within 2-4 sentences.
                    3. Use simple English.
                    4. Avoid unnecessary explanations.
                    5. Be polite and professional.
                    6. Answer only what the customer asks.
                    """),
                        *chat_history,
                        HumanMessage(content=user_input),
                    ]
                )

                answer = response.content
            except Exception as e:
                answer = "Sorry, something went wrong. Please try again."
                print(f"Error: {e}")
                answer = None  #  error aane pe ye code chalega to error na store ho jaye memory me is liye ye kiye hai 

            st.markdown(answer)
    if answer is not None:
         st.session_state.messages.append(
        {"role": "assistant", "content": answer}  # ye chat history me save kar rha hai
        )
    if classification is not None:
        with st.expander("Customer Query Analysis"):
    
            col1, col2, col3 = st.columns(3)
    
            col1.metric("Category", classification.category)
            col2.metric("Priority", classification.priority)
            col3.metric("Sentiment", classification.sentiment)
    
            st.write("**Summary:**")
            st.write(classification.summary)