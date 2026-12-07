from fastapi import FastAPI
from fastapi.responses import FileResponse
from data import COUNTRIES
from speech_builder import build_speech
from poi import get_random_poi
from position_paper import build_position_paper
from muns import get_muns

app = FastAPI(title="GAVEL")

@app.get("/")
def home():
    return {
        "message": "GAVEL is alive!",
        "countries": list(COUNTRIES.keys()),
        "features": [
            "speech",
            "poi-with-hidden-answer",
            "position-paper",
            "roman-urdu",
            "upcoming-muns-pakistan",
            "my-account-dashboard"
        ]
    }

@app.get("/speech")
def get_speech(country: str, topic: str, tone: str = "Diplomatic"):
    return build_speech(country, topic, tone)

@app.get("/poi")
def get_poi(topic: str):
    # Returns both question and answer
    # Frontend HIDES answer until user clicks "Show Answer"
    # Example return: {"q": "...", "a": "..."}
    result = get_random_poi(topic)
    return {
        "topic": topic,
        "question": result["q"],
        "q": result["q"],
        "answer": result["a"],
        "a": result["a"]
    }

@app.get("/position-paper")
def get_position_paper(country: str, topic: str):
    return build_position_paper(country, topic)

@app.get("/muns")
def get_upcoming_muns():
    return {"muns": get_muns()}

@app.get("/countries")
def get_countries():
    return {"countries": list(COUNTRIES.keys())}

@app.get("/app")
def serve_app():
    return FileResponse("index.html")