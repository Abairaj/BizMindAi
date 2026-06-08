from backend.nlp.text_processor import preprocess_text


def classify_intent(query):

    processed = preprocess_text(query)

    lemmas = set(processed["lemmas"])

    revenue_words = {
        "revenue",
        "earning",
        "income",
        "sale"
    }

    product_words = {
        "product",
        "item"
    }

    region_words = {
        "region",
        "area",
        "location"
    }

    quantity_words = {
        "quantity",
        "unit",
        "sold"
    }

    forecast_words = {
        "forecast",
        "predict",
        "future",
        "estimate"
    }

    if lemmas & revenue_words:
        return "revenue"

    if lemmas & product_words:
        return "product"

    if lemmas & region_words:
        return "region"

    if lemmas & quantity_words:
        return "quantity"

    if lemmas & forecast_words:
        return "forecast"

    return "unknown"