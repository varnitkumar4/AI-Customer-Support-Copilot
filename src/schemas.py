
from pydantic import BaseModel, Field
from typing import Literal


class CustomerQuery(BaseModel):

    category: Literal[
        "Refund",
        "Order",
        "Payment",
        "Product",
        "Other"
    ] = Field(description="Customer query category")

    priority: Literal[
        "Low",
        "Medium",
        "High"
    ] = Field(description="Customer query priority")

    sentiment: Literal[
        "Positive",
        "Neutral",
        "Negative"
    ] = Field(description="Customer sentiment")

    summary: str = Field(
        description="Short summary of customer query"
    )

class IntentResult(BaseModel):
    intent: Literal["Support", "General"] = Field(
        description="Determine whether the user query is related to customer support or general conversation"
    )