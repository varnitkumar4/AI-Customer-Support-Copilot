def needs_classification(query):

    support_keywords = [
    "refund",
    "return",
    "order",
    "payment",
    "damaged",
    "delivery",
    "cancel",
    "complaint",
    "product",
    "money back"
]
    query = query.lower()

    return any(
        keyword in query
        for keyword in support_keywords
    )