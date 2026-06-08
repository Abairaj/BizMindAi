from backend.nlp.intent_classifier import (
    classify_intent
)


def process_query(
    query,
    total_revenue,
    total_quantity,
    top_product,
    highest_region,
    predictions
):

    intent = classify_intent(query)

    if intent == "revenue":

        return (
            f"Total revenue is "
            f"₹{total_revenue:,.0f}"
        )

    elif intent == "product":

        return (
            f"The best performing product "
            f"is {top_product}"
        )

    elif intent == "region":

        return (
            f"{highest_region} generated "
            f"the highest revenue."
        )

    elif intent == "quantity":

        return (
            f"Total units sold are "
            f"{total_quantity:,}"
        )

    elif intent == "forecast":

        return (
            f"""
Forecast for next 3 months:

Month 1:
₹{predictions[0]:,.0f}

Month 2:
₹{predictions[1]:,.0f}

Month 3:
₹{predictions[2]:,.0f}
"""
        )

    return (
        "Sorry, I could not understand "
        "your question."
    )