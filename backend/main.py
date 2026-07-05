from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from extractor import download_audio
from transcriber import transcribe_audio
from claim_extractor import extract_claims
from verifier import verify_claims
from scorer import score_all
import os

app = FastAPI(title="Fact Checker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    url: str

@app.get("/")
def root():
    return {"status": "Fact Checker API is running"}

@app.post("/analyze")
def analyze(req: VideoRequest):
    audio_path = None
    try:
        print("Step 1: Downloading audio...")
        audio_path = download_audio(req.url)
        print(f"Audio saved to: {audio_path}")

        print("Step 2: Transcribing audio...")
        transcript = transcribe_audio(audio_path)
        print(f"Transcript preview: {transcript[:100]}")

        print("Step 3: Extracting claims...")
        claims = extract_claims(transcript)
        print(f"Found {len(claims)} claims")

        print("Step 4: Verifying claims on web...")
        verified = verify_claims(claims)

        print("Step 5: Scoring...")
        result = score_all(verified)

        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)

        return {
            "status": "success",
            "transcript": transcript,
            "overall_score": result["overall_score"],
            "overall_verdict": result["overall_verdict"],
            "claims": result["claims"]
        }

    except Exception as e:
        import traceback
        print(traceback.format_exc())
        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)
        raise HTTPException(status_code=500, detail=str(e))