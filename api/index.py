import os, json
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from muns import get_muns, get_muns_by_city

app = FastAPI(title="GAVEL")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def find_file(name):
    here = os.path.dirname(__file__)
    for p in [os.path.join(here, "..", name), os.path.join(here, name), os.path.join(os.getcwd(), name)]:
        if os.path.exists(p):
            return p
    return None

COUNTRIES = {
    "Pakistan": {"stance": "Sovereignty, development, peace, Kashmir, climate justice", "allies": "China, Turkiye, Saudi Arabia, OIC"},
    "India": {"stance": "Development, security, regional leadership", "allies": "USA, Japan, Australia, France"},
    "USA": {"stance": "Democracy, human rights, security, free markets", "allies": "UK, France, Japan, 【entity-NATO¦canonical_name=NATO】"},
    "China": {"stance": "Sovereignty, development, non-interference, Belt and Road", "allies": "Russia, Pakistan, Global South"},
    "UK": {"stance": "Human rights, rule of law, climate, multilateralism", "allies": "USA, 【entity-EU¦canonical_name=EU】, Commonwealth"},
    "Russia": {"stance": "Sovereignty, multipolar world, security", "allies": "China, Belarus, BRICS"},
    "France": {"stance": "Diplomacy, climate, human rights, 【entity-EU¦canonical_name=EU】 leadership", "allies": "Germany, 【entity-EU¦canonical_name=EU】, USA"},
    "Germany": {"stance": "Climate, human rights, 【entity-EU¦canonical_name=EU】, multilateralism", "allies": "France, 【entity-EU¦canonical_name=EU】, USA"},
    "Turkiye": {"stance": "Regional peace, Muslim world, mediation", "allies": "Pakistan, Azerbaijan, Qatar"},
    "Saudi Arabia": {"stance": "Islamic leadership, energy, Vision 2030", "allies": "USA, Pakistan, GCC"},
    "Iran": {"stance": "Sovereignty, resistance, regional influence", "allies": "Russia, China"},
    "Israel": {"stance": "Security, self-defence, innovation", "allies": "USA, India, UAE"},
    "Palestine": {"stance": "Self-determination, occupation end, human rights", "allies": "Arab League, OIC, Global South"},
    "Ukraine": {"stance": "Sovereignty, territorial integrity, democracy", "allies": "USA, 【entity-EU¦canonical_name=EU】, UK"},
    "Japan": {"stance": "Peace, disarmament, development aid", "allies": "USA, India, Australia"},
}

POI_BANK = {
    "General": [
        {"q": "Your speech sounds good, but what is your concrete solution?", "a": "Our solution has three steps: immediate action, a funded mechanism, and a review body to report back in 6 months."},
        {"q": "How will you fund your proposal?", "a": "Through existing UN budgets, voluntary contributions, and public-private partnerships, with full transparency."},
        {"q": "Why should we trust your country on this issue?", "a": "Judge us by our record and our commitments here today, not by stereotypes. We are ready to be held accountable."},
    ]
}

@app.get("/", response_class=HTMLResponse)
def home():
    return "<h2>GAVEL is running. Go to /app</h2><a href='/app'>Open App</a>"

@app.get("/app", response_class=HTMLResponse)
def serve_app():
    path = find_file("index.html")
    if not path:
        return "<h2>index.html not found</h2>"
    with open(path, encoding="utf-8") as f:
        return f.read()

@app.get("/logo.png")
def serve_logo():
    path = find_file("logo.png")
    if not path:
        return {"error": "logo not found"}
    return FileResponse(path, media_type="image/png")

@app.get("/muns")
def muns():
    return {"muns": get_muns()}

@app.get("/muns-by-city")
def muns_by_city():
    return {"cities": get_muns_by_city()}

@app.post("/speech")
def make_speech(country: str = Form(...), committee: str = Form("UNHRC"), topic: str = Form(...), stance: str = Form(""), duration: str = Form("60"), language: str = Form("english")):
    info = COUNTRIES.get(country, {"stance": "Peace, development, cooperation", "allies": "All member states"})
    real_stance = stance if stance else info["stance"]
    speech = f"Honorable Chair, Distinguished Delegates, the delegation of {country} is honored to address this {committee} on {topic}.\n\n{country} believes in {real_stance}. We stand with our partners including {info['allies']}. We cannot ignore the human cost of inaction. Our position is clear: protect civilians, uphold international law, and act with accountability.\n\nTherefore, {country} proposes three steps. First, an immediate and verifiable action to stop harm. Second, a funded mechanism with transparent reporting. Third, a review in six months so this committee can measure progress, not just promises.\n\nWe call on all delegations to work with {country} for a solution that is fair, practical, and humane. Thank you."
    return {"speech": speech}

@app.get("/poi")
def get_poi(topic: str = "General"):
    return {"topic": "General", "questions": POI_BANK["General"]}

@app.post("/position-paper")
def position_paper(country: str = Form(...), committee: str = Form(...), topic: str = Form(...)):
    info = COUNTRIES.get(country, {"stance": "Peace, development, cooperation", "allies": "All member states"})
    paper = f"POSITION PAPER\nCountry: {country}\nCommittee: {committee}\nTopic: {topic}\n\n1. BACKGROUND\n{topic} affects millions and threatens peace and development.\n\n2. COUNTRY POSITION\n{country} stands for {info['stance']}. Partners: {info['allies']}.\n\n3. SOLUTIONS\na) Immediate action to protect civilians.\nb) Funded, transparent mechanism.\nc) Review in six months.\n\n4. CONCLUSION\n{country} is ready to work with all delegations."
    return {"paper": paper}

@app.post("/signup")
def signup(name: str = Form(...), email: str = Form(...), city: str = Form("")):
    return {"ok": True}