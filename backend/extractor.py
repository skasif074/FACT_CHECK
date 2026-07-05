import yt_dlp
import os
import uuid

BASE_DIR = r"C:\Users\Proxy Server\Desktop\FACT CHECK"
TEMP_DIR = os.path.join(BASE_DIR, "temp_audio")
FFMPEG_PATH = r"C:\ffmpeg\bin\ffmpeg.exe"
COOKIES_FILE = os.path.join(BASE_DIR, "cookies.txt")

os.makedirs(TEMP_DIR, exist_ok=True)

def download_audio(url: str) -> str:
    file_id = str(uuid.uuid4())
    output_path = os.path.join(TEMP_DIR, file_id)

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path + ".%(ext)s",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "128",
        }],
        "ffmpeg_location": FFMPEG_PATH,
        "quiet": True,
        "no_warnings": True,
        "http_headers": {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        },
    }

    if os.path.exists(COOKIES_FILE):
        ydl_opts["cookiefile"] = COOKIES_FILE

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return output_path + ".mp3"