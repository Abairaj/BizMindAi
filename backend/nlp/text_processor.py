import spacy

# Load spaCy model once when application starts
nlp = spacy.load("en_core_web_sm")


def preprocess_text(text):
    """
    Perform NLP preprocessing using spaCy.

    Returns:
        dict containing:
        - tokens
        - lemmas
        - entities
    """

    doc = nlp(text.lower())

    tokens = [
        token.text
        for token in doc
        if not token.is_stop
        and not token.is_punct
    ]

    lemmas = [
        token.lemma_
        for token in doc
        if not token.is_stop
        and not token.is_punct
    ]

    entities = [
        {
            "text": ent.text,
            "label": ent.label_
        }
        for ent in doc.ents
    ]

    return {
        "tokens": tokens,
        "lemmas": lemmas,
        "entities": entities
    }