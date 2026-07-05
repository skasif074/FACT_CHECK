import requests
import os
from dotenv import load_dotenv

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")

TRUSTED_SOURCES = [
    "reuters.com", "apnews.com", "bbc.com", "npr.org",
    "theguardian.com", "nytimes.com", "washingtonpost.com",
    "factcheck.org", "snopes.com", "politifact.com"
]

def search_claim(claim: str) -> dict:
    try:
        params = {
            "q": claim,
            "api_key": SERPAPI_KEY,
            "engine": "google",
            "num": 5,
        }
        response = requests.get("https://serpapi.com/search", params=params, timeout=10)
        data = response.json()

        results = []
        trusted_hits = 0

        for r in data.get("organic_results", []):
            link = r.get("link", "")
            title = r.get("title", "")
            snippet = r.get("snippet", "")

            is_trusted = any(source in link for source in TRUSTED_SOURCES)
            if is_trusted:
                trusted_hits += 1

            results.append({
                "title": title,
                "link": link,
                "snippet": snippet,
                "trusted": is_trusted
            })

        return {
            "claim": claim,
            "results": results[:5],
            "trusted_hits": trusted_hits,
            "total_results": len(results)
        }

    except Exception as e:
        return {
            "claim": claim,
            "results": [],
            "trusted_hits": 0,
            "total_results": 0,
            "error": str(e)
        }

def verify_claims(claims: list) -> list:
    verified = []
    for item in claims[:5]:
        result = search_claim(item["claim"])
        result["entities"] = item.get("entities", [])
        verified.append(result)
    return verified