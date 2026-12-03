import pytest
from langchain_core.messages import SystemMessage, HumanMessage
from src.llm import intent_model


@pytest.mark.parametrize("query, expected", [
    ("I want my money back.", "Support"),
    ("Where is my order?", "Support"),
    ("Hi, how are you?", "General"),
    ("Tell me a joke.", "General"),
])


def test_intent_classification(query, expected):

    response = intent_model.invoke([
        SystemMessage(content="""
            You are an intent classification system.
            Classify customer support queries as Support.
            Classify greetings and general conversations as General.
            Never answer the user's query.
        """),
        HumanMessage(content=query)
    ])

    assert response.intent == expected



# @pytest.mark.parametrize → Ek hi function se multiple test cases run kar sakte hain.
# test_intent_classification() → Pytest is function ko automatically discover karega.
# assert → Actual result aur expected result compare karega.