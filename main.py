from fastapi import FastAPI
from fastapi.responses import FileResponse
from data import COUNTRIES
from speech_builder import build_speech

app = FastAPI(title="GAVEL")

@app.get("/")
def home():
    return {"message": "GAVEL is alive!", "countries": list(COUNTRIES.keys())}

@app.get("/speech")
def get_speech(country: str, topic: str, tone: str = "Diplomatic"):
    return build_speech(country, topic, tone)

@app.get("/app")
def serve_app():
    return FileResponse("index.html")