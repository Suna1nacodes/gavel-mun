import os
import json
import urllib.request
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

app = FastAPI(title="GAVEL")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Vercel new routing fix - /api/index/speech -> /speech
async def strip_api_prefix(request, call_next):
    path = request.scope["path"]
    for prefix in ["/api/index.py", "/api/index"]:
        if path.startswith(prefix):
            path = path[len(prefix):] or "/"
            request.scope["path"] = path
            request.scope["raw_path"] = path.encode()
            break
    return await call_next(request)

app.add_middleware(BaseHTTPMiddleware, dispatch=strip_api_prefix)

GOOGLE_SHEET_URL = "https://script.google.com/macros/s/AKfycbwUIaEWpY0FWQyiW1ykoyZE8NV6bXmOsXtuULqL7L8pAM1Xm864c1ECJPZ6L3_XFOY/exec"

def find_file(name):
    here = os.path.dirname(__file__)
    for p in [os.path.join(here, "..", name), os.path.join(here, name), os.path.join(os.getcwd(), name)]:
        if os.path.exists(p):
            return p
    return None

MUNS = [
    {"name": "LUMUN 23 - LUMS", "city": "Lahore", "date": "Jan 4-7, 2027", "fee": "PKR 8,000", "link": "https://www.instagram.com/lumun.lums/"},
    {"name": "LC MUN - Lahore College", "city": "Lahore", "date": "Check official page", "fee": "Check official page", "link": "https://www.instagram.com/"},
    {"name": "LGS MUN", "city": "Lahore", "date": "Check official page", "fee": "Check official page", "link": "https://www.instagram.com/"},
    {"name": "BNU MUN", "city": "Lahore", "date": "Check official page", "fee": "Check official page", "link": "https://www.instagram.com/"},
    {"name": "NUST MUN - Islamabad", "city": "Islamabad", "date": "Check official page", "fee": "Check official page", "link": "https://www.instagram.com/"},
    {"name": "IBA MUN - Karachi", "city": "Karachi", "date": "Check official page", "fee": "Check official page", "link": "https://www.instagram.com/"},
    {"name": "FAST MUN - Islamabad", "city": "Islamabad", "date": "Check official page", "fee": "Check official page", "link": "https://www.instagram.com/"},
]

COUNTRIES = {
    "Pakistan": "Sovereignty, development, peace, Kashmir, climate justice",
    "India": "Development, security, regional leadership",
    "USA": "Democracy, human rights, security, free markets",
    "China": "Sovereignty, development, non-interference, Belt and Road",
    "UK": "Human rights, rule of law, climate, multilateralism",
    "Russia": "Sovereignty, multipolar world, security",
    "France": "Diplomacy, climate, human rights, EU leadership",
    "Germany": "Climate, human rights, EU, multilateralism",
    "Turkiye": "Regional peace, Muslim world, mediation",
    "Saudi Arabia": "Islamic leadership, energy, Vision 2030",
    "Iran": "Sovereignty, resistance, regional influence",
    "Israel": "Security, self-defence, innovation",
    "Palestine": "Self-determination, occupation end, human rights",
    "Ukraine": "Sovereignty, territorial integrity, democracy",
    "Japan": "Peace, disarmament, development aid",
}

@app.get("/", response_class=HTMLResponse)
def home():
    path = find_file("index.html")
    if not path:
        return "<h2>GAVEL is running. Go to /</h2>"
    with open(path, encoding="utf-8") as f:
        return f.read()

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
    return {"muns": MUNS}

@app.get("/muns-by-city")
def muns_by_city():
    cities = {}
    for m in MUNS:
        cities.setdefault(m["city"], []).append(m)
    return {"cities": cities}

@app.post("/speech")
def make_speech(country: str = Form(...), committee: str = Form("UNHRC"), topic: str = Form(...), stance: str = Form(""), duration: str = Form("60"), language: str = Form("english")):
    real_stance = stance if stance else COUNTRIES.get(country, "Peace, development, cooperation")
    speech = f"Honorable Chair, Distinguished Delegates, the delegation of {country} is honored to address this {committee} on {topic}.\n\n{country} believes in {real_stance}. We cannot ignore the human cost of inaction. Our position is clear: protect civilians, uphold international law, and act with accountability.\n\nTherefore, {country} proposes three steps. First, an immediate and verifiable action to stop harm. Second, a funded mechanism with transparent reporting. Third, a review in six months so this committee can measure progress, not just promises.\n\nWe call on all delegations to work with {country} for a solution that is fair, practical, and humane. Thank you."
    return {"speech": speech}

@app.get("/poi")
def get_poi(topic: str = "General"):
    return {"topic": "General", "questions": [
        {"q": "Your speech sounds good, but what is your concrete solution?", "a": "Our solution has three steps: immediate action, a funded mechanism, and a review body to report back in 6 months."},
        {"q": "How will you fund your proposal?", "a": "Through existing UN budgets, voluntary contributions, and public-private partnerships, with full transparency."},
        {"q": "Why should we trust your country on this issue?", "a": "Judge us by our record and our commitments here today, not by stereotypes. We are ready to be held accountable."},
    ]}

@app.post("/position-paper")
def position_paper(country: str = Form(...), committee: str = Form(...), topic: str = Form(...)):
    stance = COUNTRIES.get(country, "Peace, development, cooperation")
    paper = f"POSITION PAPER\nCountry: {country}\nCommittee: {committee}\nTopic: {topic}\n\n1. BACKGROUND\n{topic} affects millions and threatens peace and development.\n\n2. COUNTRY POSITION\n{country} stands for {stance}.\n\n3. SOLUTIONS\na) Immediate action to protect civilians.\nb) Funded, transparent mechanism.\nc) Review in six months.\n\n4. CONCLUSION\n{country} is ready to work with all delegations."
    return {"paper": paper}

@app.post("/signup")
def signup(name: str = Form(...), email: str = Form(...), city: str = Form("")):
    try:
        data = json.dumps({"name": name, "email": email, "city": city}).encode("utf-8")
        req = urllib.request.Request(GOOGLE_SHEET_URL, data=data, headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=5)
    except Exception as e:
        print("Sheet error:", e)
    return {"ok": True}
# Vercel calls /api/index, /api/index.py, /app, / - sab ko index.html do
@app.get("/api/index")
@app.get("/api/index.py")
@app.get("/api/index/app")
@app.get("/api/index/")
def serve_api_index():
    path = find_file("index.html")
    if not path:
        return HTMLResponse("<h2>GAVEL is running - index.html not found</h2>")
    with open(path, encoding="utf-8") as f:
        return HTMLResponse(f.read())

@app.get("/{full_path:path}")
def catch_all(full_path: str):
    # Agar koi unknown path aaye to bhi GAVEL splash dikhao, Not Found nahi
    if full_path in ["", "app", "api/index", "api/index.py"]:
        path = find_file("index.html")
        if path:
            with open(path, encoding="utf-8") as f:
                return HTMLResponse(f.read())
    return {"detail": "Not Found - try /"}
handler = app