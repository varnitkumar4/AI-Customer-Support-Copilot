from src.llm import structured_model
import pytest

def test_structured_output():

    query = """
    I received a damaged product.
    I want a refund immediately.
    """

    response = structured_model.invoke(query)

    assert response.category in [
        "Refund", "Order", "Payment", "Product", "Other"
    ]

    assert response.priority in [
        "Low", "Medium", "High"
    ]

    assert response.sentiment in [
        "Positive", "Neutral", "Negative"
    ]

    assert response.summary.strip() != ""

    assert response.recommended_action.strip() != ""

@pytest.mark.parametrize("query, expected_priority", [
    ("My payment was deducted twice.", "High"),
    ("My product is damaged.", "High"),
    ("Where is my order?", "Medium"),
    ("I want to return my product.", "Medium"),
    ("What are your product features?", "Low"),
])
def test_priority_classification(query, expected_priority):

    response = structured_model.invoke(query)

    assert response.priority == expected_priority



#         Code	                                      Purpose
# def test_structured_output()	            Pytest ko test function identify karne deta hai
# assert response.category in [...]     	Category valid hai ya nahi
# assert response.priority in [...]	        Priority valid hai ya nahi
# assert response.sentiment in [...]  	    Sentiment valid hai ya nahi
# assert response.summary.strip() != ""	    Summary empty nahi honi chahiye