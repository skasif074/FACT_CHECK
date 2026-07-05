import whisper
import os

os.environ["PATH"] = r"C:\ffmpeg\bin" + os.pathsep + os.environ.get("PATH", "")

model = None

def load_model():
    global model
    if model is None:
        print("Loading Whisper Model")
        model = whisper.load_model("base")
        print("Whisper model loaded")
    return model

def transcribe_audio(audio_path: str) -> str:
    m = load_model()
    result = m.transcribe(audio_path)
    return result["text"].strip()