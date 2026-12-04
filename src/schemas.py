from pydantic import BaseModel, Field
from typing import Literal


class CustomerQuery(BaseModel):

    category: Literal["Refund", "Order", "Payment", "Product", "Other"] = Field(
        description="Customer query category"
    )

    priority: Literal["Low", "Medium", "High"] = Field(description="""
    Classify customer query priority using these rules:

    High:
    - Duplicate payment or incorrect financial charges.
    - Payment deducted but order not placed.
    - Serious product damage or safety issues.
    - Urgent complaints requiring immediate attention.

    Medium:
    - Order tracking and delivery delays.
    - Refund or return requests.
    - Missing package or incorrect product received.

    Low:
    - General product information.
    - Product features and specifications.
    - Basic questions and non-urgent inquiries.
    """)

    sentiment: Literal["Positive", "Neutral", "Negative"] = Field(
        description="Customer sentiment"
    )

    summary: str = Field(description="Short summary of customer query")

    recommended_action: str = Field(description="""
    Suggest one practical next action for the customer support agent.
    Do not claim that any refund, replacement or other action
    has already been completed.
    """)


class IntentResult(BaseModel):
    intent: Literal["Support", "General"] = Field(
        description="Determine whether the user query is related to customer support or general conversation"
    )
