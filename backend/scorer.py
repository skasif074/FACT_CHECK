import re

TRUSTED_SOURCES = {
    # international wire services
    "reuters.com": 10,
    "apnews.com": 10,
    "afp.com": 9,

    # western outlets
    "bbc.com": 9,
    "bbc.co.uk": 9,
    "npr.org": 9,
    "theguardian.com": 8,
    "nytimes.com": 8,
    "washingtonpost.com": 8,
    "economist.com": 8,
    "foreignpolicy.com": 8,
    "ft.com": 8,
    "wsj.com": 8,
    "nbcnews.com": 7,
    "cbsnews.com": 7,
    "abcnews.go.com": 7,
    "cnn.com": 7,

    # middle east / global
    "aljazeera.com": 8,
    "france24.com": 7,
    "dw.com": 7,
    "euronews.com": 7,
    "middleeasteye.net": 6,

    # indian outlets
    "thehindu.com": 8,
    "indianexpress.com": 8,
    "ndtv.com": 7,
    "hindustantimes.com": 7,
    "timesofindia.indiatimes.com": 7,
    "economictimes.indiatimes.com": 7,
    "thehindubusinessline.com": 6,
    "theprint.in": 7,
    "scroll.in": 6,
    "thewire.in": 6,
    "ani.in": 6,

    # south asian / pakistan
    "dawn.com": 7,
    "geo.tv": 6,
    "thenews.com.pk": 6,
    "tribune.com.pk": 6,

    # think tanks / fact checkers
    "cfr.org": 9,
    "brookings.edu": 9,
    "rand.org": 9,
    "factcheck.org": 10,
    "snopes.com": 10,
    "politifact.com": 10,

    # reference
    "wikipedia.org": 5,
    "un.org": 9,
    "who.int": 9,
}

OPINION_SIGNALS = [
    "what kind", "what do you think", "how do you feel",
    "what is your", "in your opinion", "would you say",
    "what are your thoughts", "how likely", "what happens if",
    "how much input", "how likely is"
]

FACTUAL_SIGNALS = [
    "is", "are", "was", "were", "has", "have", "had",
    "confirmed", "signed", "announced", "agreed", "stated",
    "according to", "reported", "will not", "cannot", "percent",
    "million", "billion", "treaty", "deal", "agreement"
]

GEOPOLITICAL_KEYWORDS = [
    "iran", "oman", "hormuz", "strait", "nuclear", "sanctions",
    "israel", "us military", "pentagon", "nato", "un", "united nations",
    "ceasefire", "war", "missile", "drone", "oil", "opec",
    "india", "pakistan", "kashmir", "jammu", "unsc", "security council",
    "china", "russia", "ukraine", "taiwan", "gaza", "palestine",
    "embassy", "diplomat", "minister", "prime minister", "president",
    "bilateral", "treaty", "summit", "resolution", "sovereignty",
    "internal matter", "co-chair", "representative", "forum"
]

def is_opinion(claim: str) -> bool:
    lower = claim.lower()
    return any(signal in lower for signal in OPINION_SIGNALS)


def is_factual(claim: str) -> bool:
    lower = claim.lower()
    return any(signal in lower for signal in FACTUAL_SIGNALS)


def is_geopolitical(claim: str) -> bool:
    lower = claim.lower()
    return any(kw in lower for kw in GEOPOLITICAL_KEYWORDS)


def get_source_weight(link: str) -> int:
    for domain, weight in TRUSTED_SOURCES.items():
        if domain in link:
            return weight
    return 0


def score_claim(verified_claim: dict) -> dict:
    claim_text = verified_claim.get("claim", "")
    results = verified_claim.get("results", [])

    # opinions can't really be fact-checked — treat as neutral
    if is_opinion(claim_text):
        return {
            "claim": claim_text,
            "score": 55,
            "verdict": "OPINION",
            "color": "yellow",
            "sources": results,
            "entities": verified_claim.get("entities", [])
        }

    # calculate weighted source score
    total_weight = 0
    max_possible = 30  # 3 top sources × 10 max weight each
    fact_check_bonus = 0
    coverage_count = 0

    for r in results[:5]:
        link = r.get("link", "")
        weight = get_source_weight(link)
        total_weight += weight
        coverage_count += 1

        if any(fc in link for fc in ["snopes.com", "factcheck.org", "politifact.com"]):
            fact_check_bonus = 15

    # base score from source weights (0-70 range)
    if coverage_count > 0:
        source_score = min((total_weight / max_possible) * 70, 70)
    else:
        source_score = 0

    # bonus: geopolitical claims covered by any news = more lenient
    geo_bonus = 0
    if is_geopolitical(claim_text) and coverage_count >= 2:
        geo_bonus = 15

    # bonus: factual language in claim + results exist
    factual_bonus = 10 if is_factual(claim_text) and coverage_count >= 1 else 0

    # bonus: multiple results = claim is being discussed
    coverage_bonus = min(coverage_count * 3, 12)

    raw_score = source_score + fact_check_bonus + geo_bonus + factual_bonus + coverage_bonus
    score = max(10, min(100, round(raw_score)))

    if score >= 72:
        verdict = "LIKELY TRUE"
        color = "green"
    elif score >= 42:
        verdict = "UNVERIFIED"
        color = "yellow"
    else:
        verdict = "LIKELY FALSE"
        color = "red"

    return {
        "claim": claim_text,
        "score": score,
        "verdict": verdict,
        "color": color,
        "sources": results,
        "entities": verified_claim.get("entities", [])
    }


def score_all(verified_claims: list) -> dict:
    if not verified_claims:
        return {
            "overall_score": 0,
            "overall_verdict": "NO CLAIMS FOUND",
            "claims": []
        }

    scored = [score_claim(c) for c in verified_claims]

    # opinions don't drag the overall score down
    factual_scores = [c["score"] for c in scored if c["verdict"] != "OPINION"]
    opinion_scores = [c["score"] for c in scored if c["verdict"] == "OPINION"]

    if factual_scores:
        overall = round(
            (sum(factual_scores) * 0.8 + sum(opinion_scores) * 0.2)
            / (len(factual_scores) * 0.8 + len(opinion_scores) * 0.2 + 1e-9)
        )
    else:
        overall = round(sum(opinion_scores) / len(opinion_scores)) if opinion_scores else 0

    overall = max(0, min(100, overall))

    if overall >= 72:
        overall_verdict = "LIKELY TRUE"
    elif overall >= 42:
        overall_verdict = "UNVERIFIED"
    else:
        overall_verdict = "LIKELY FALSE"

    return {
        "overall_score": overall,
        "overall_verdict": overall_verdict,
        "claims": scored
    }