from fastapi import FastAPI
from fastapi.responses import FileResponse
from data import COUNTRIES
from speech_builder import build_speech
from poi import get_random_poi
from position_paper import build_position_paper

app = FastAPI(title="GAVEL")

@app.get("/")
def home():
    return {"message": "GAVEL is alive!", "countries": list(COUNTRIES.keys())}

@app.get("/speech")
def get_speech(country: str, topic: str, tone: str = "Diplomatic"):
    return build_speech(country, topic, tone)

@app.get("/poi")
def get_poi(topic: str):
    return {"topic": topic, "question": get_random_poi(topic)}

@app.get("/position-paper")
def get_position_paper(country: str, topic: str):
    return build_position_paper(country, topic)

@app.get("/app")
def serve_app():
    return FileResponse("index.html")