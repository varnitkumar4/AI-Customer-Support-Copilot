
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import streamlit as st

from src.llm import model, structured_model, intent_model
from src.rag import rag_chain


st.set_page_config(
    page_title="AI Customer Support Copilot",
    page_icon="🤝",
    layout="centered"
)

st.title("AI Customer Support Copilot")
st.caption("Your AI-powered customer support assistant")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize pending FAQ question
if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
chat_input = st.chat_input("How can I help you today?")

# FAQ click or manually typed question
user_input = st.session_state.pending_question or chat_input

# Clear pending question after reading
if st.session_state.pending_question:
    st.session_state.pending_question = None


if user_input:

    intent = None
    classification = None
    answer = None
    response_failed = False

    # Customer query classification
    try:
        intent = intent_model.invoke(
            [
                SystemMessage(content="""
                    You are a customer support intent classification system.

                    Classify queries related to the following as Support:
                    1. Refunds and returns.
                    2. Orders and deliveries.
                    3. Payments and billing.
                    4. Product information and features.
                    5. Product complaints and damaged products.

                    Classify greetings, jokes, education questions
                    and unrelated general conversations as General.

                    Never answer the user's query.
                """),
                HumanMessage(content=user_input),
            ]
        )

        print("Detected Intent:", intent.intent)

        if intent.intent == "Support":
            classification = structured_model.invoke(user_input)

        if classification is not None:
            print("Customer Priority:", classification.priority)

    except Exception as e:
        print(f"Classification Error: {e}")


    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })


    # Prepare chat history
    chat_history = []

    for message in st.session_state.messages[-11:-1]:

        if message["role"] == "user":
            chat_history.append(
                HumanMessage(content=message["content"])
            )

        else:
            chat_history.append(
                AIMessage(content=message["content"])
            )


    # Convert chat history into readable text
    chat_history_text = "\n".join(
        f"{message.type}: {message.content}"
        for message in chat_history
    )


    with st.chat_message("user"):
        st.markdown(user_input)


    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                if intent and intent.intent == "Support":

                    # Conversation-aware RAG
                    answer = rag_chain.invoke({
                        "question": user_input,
                        "chat_history": chat_history_text
                    })

                else:

                    # General queries use normal LLM
                    response = model.invoke(
                        [
                            SystemMessage(content=f"""
                                You are a professional customer support assistant.

                                Customer Priority: {
                                    classification.priority
                                    if classification else "Not Applicable"
                                }

                                Follow these rules:
                                1. Give short and clear answers.
                                2. Keep answers within 2-4 sentences.
                                3. Use simple English.
                                4. Avoid unnecessary explanations.
                                5. Be polite and professional.
                                6. Answer only what the customer asks.
                                7. Never invent order status or tracking information.
                                8. Never claim to have processed a refund or replacement.
                            """),
                            *chat_history,
                            HumanMessage(content=user_input),
                        ]
                    )

                    answer = response.content

            except Exception as e:
                print(f"Error: {e}")
                response_failed = True

            if response_failed:
                st.error("Sorry, something went wrong. Please try again.")
            else:
                st.markdown(answer)


    # Save assistant response only if generation succeeded
    if not response_failed and answer is not None:
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


    # Customer Query Analysis
    if classification is not None:

        with st.expander("Customer Query Analysis"):

            col1, col2, col3 = st.columns(3)

            col1.metric("Category", classification.category)

            priority_colors = {
                "High": "🔴",
                "Medium": "🟠",
                "Low": "🟢"
            }

            priority_icon = priority_colors.get(
                classification.priority, "⚪"
            )

            col2.metric(
                "Priority",
                f"{priority_icon} {classification.priority}"
            )

            col3.metric("Sentiment", classification.sentiment)

            st.write("**Summary:**")
            st.write(classification.summary)

            st.write("**Recommended Action:**")
            st.info(classification.recommended_action)


# Frequently Asked Questions - Always at the bottom
st.markdown("### Frequently Asked Questions")

faq_questions = [
    "Where is my order?",
    "How can I get a refund?",
    "What are the delivery times?",
    "How can I return a product?",
    "What is the warranty policy?",
    "What if my payment failed?"
]

faq_columns = st.columns(2)

for index, question in enumerate(faq_questions):

    with faq_columns[index % 2]:

        if st.button(
            question,
            key=f"faq_{index}",
            use_container_width=True
        ):
            st.session_state.pending_question = question
            st.rerun()
