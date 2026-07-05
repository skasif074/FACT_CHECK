import spacy

nlp = None

def load_nlp():
    global nlp
    if nlp is None:
        nlp = spacy.load("en_core_web_sm")
    return nlp

def extract_claims(text: str) -> list:
    n = load_nlp()
    doc = n(text)
    claims = []

    for sent in doc.sents:
        sent_text = sent.text.strip()

        if len(sent_text) < 25:
            continue

        # skip questions — they can't be fact-checked
        if sent_text.endswith("?"):
            continue

        # skip filler phrases
        filler = ["thank you", "thanks for", "good morning", "good evening",
                  "joining us", "welcome back", "let's bring in", "i want to"]
        if any(f in sent_text.lower() for f in filler):
            continue

        has_entity = len(sent.ents) > 0
        has_verb = any(t.pos_ == "VERB" for t in sent)

        if has_entity and has_verb:
            entities = [{"text": e.text, "label": e.label_} for e in sent.ents]
            claims.append({
                "claim": sent_text,
                "entities": entities
            })

    return claims[:8]