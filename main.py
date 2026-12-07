# GAVEL - MUN Speech App - Vercel Ready
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os, json
from datetime import datetime
from muns import get_muns, get_muns_by_city

app = FastAPI(title="GAVEL")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Helper - find file in root or parent (for Vercel api/ folder)
def find_file(name):
    here = os.path.dirname(__file__)
    for p in [os.path.join(here, name), os.path.join(here, "..", name), os.path.join(os.getcwd(), name)]:
        if os.path.exists(p):
            return p
    return None

COUNTRIES = {
    "Pakistan": {"stance": "Sovereignty, development, peace, Kashmir, climate justice", "allies": "China, Turkiye, Saudi Arabia, OIC"},
    "India": {"stance": "Development, security, regional leadership", "allies": "USA, Japan, Australia, France"},
    "USA": {"stance": "Democracy, human rights, security, free markets", "allies": "UK, France, Japan, NATO"},
    "China": {"stance": "Sovereignty, development, non-interference, Belt and Road", "allies": "Russia, Pakistan, Global South"},
    "UK": {"stance": "Human rights, rule of law, climate, multilateralism", "allies": "USA, EU, Commonwealth"},
    "Russia": {"stance": "Sovereignty, multipolar world, security", "allies": "China, Belarus, BRICS"},
    "France": {"stance": "Diplomacy, climate, human rights, EU leadership", "allies": "Germany, EU, USA"},
    "Germany": {"stance": "Climate, human rights, EU, multilateralism", "allies": "France, EU, USA"},
    "Turkiye": {"stance": "Regional peace, Muslim world, mediation", "allies": "Pakistan, Azerbaijan, Qatar"},
    "Saudi Arabia": {"stance": "Islamic leadership, energy, Vision 2030", "allies": "USA, Pakistan, GCC"},
    "Iran": {"stance": "Sovereignty, resistance, regional influence", "allies": "Russia, China"},
    "Israel": {"stance": "Security, self-defence, innovation", "allies": "USA, India, UAE"},
    "Palestine": {"stance": "Self-determination, occupation end, human rights", "allies": "Arab League, OIC, Global South"},
    "Ukraine": {"stance": "Sovereignty, territorial integrity, democracy", "allies": "USA, EU, UK"},
    "Japan": {"stance": "Peace, disarmament, development aid", "allies": "USA, India, Australia"},
}

POI_BANK = {
    "Climate Change": [
        {"q": "Your country is a top polluter, how can you lecture us on climate?", "a": "We accept our share of responsibility. That is why we are investing in renewables and asking for a fair transition, not exemption."},
        {"q": " Who will pay for loss and damage in poor countries?", "a": "Historical emitters must lead funding, but with transparent mechanisms so money reaches victims, not bureaucracy."},
        {"q": "Is your climate pledge realistic or just a promise?", "a": "It is backed by our national plan, budget allocation, and yearly reporting. We invite this committee to hold us accountable."},
    ],
    "Cybersecurity": [
        {"q": "How do you protect privacy while increasing surveillance?", "a": "Security without rights is not security. We support oversight, warrants, and clear limits on state power."},
        {"q": " Who is responsible when a state hacks another state?", "a": "Attribution must be evidence-based. We need an international norm, not accusations without proof."},
        {"q": "Should AI weapons be banned?", "a": "Fully autonomous lethal weapons must be banned. Human control must remain in every decision to use force."},
    ],
    "Refugees": [
        {"q": "Why should your country take more refugees?", "a": "Because protection is a shared duty. We already host many, and we ask for burden-sharing, not charity."},
        {"q": "How do you stop refugee flows at the source?", "a": "By addressing war, poverty and climate displacement, not just by closing borders."},
    ],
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

@app.get("/manifest.json")
def serve_manifest():
    return {"name": "GAVEL - MUN Speech App", "short_name": "GAVEL", "start_url": "/app", "display": "standalone", "background_color": "#04122B", "theme_color": "#04122B", "icons": [{"src": "/logo.png", "sizes": "512x512", "type": "image/png"}]}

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
    opening = f"Honorable Chair, Distinguished Delegates, the delegation of {country} is honored to address this {committee} on {topic}."
    body = f"{country} believes in {real_stance}. We stand with our partners including {info['allies']}. We cannot ignore the human cost of inaction. Our position is clear: protect civilians, uphold international law, and act with accountability."
    solution = f"Therefore, {country} proposes three steps. First, an immediate and verifiable action to stop harm. Second, a funded mechanism with transparent reporting. Third, a review in six months so this committee can measure progress, not just promises."
    closing = f"We call on all delegations to work with {country} for a solution that is fair, practical, and humane. Thank you."
    speech = f"{opening}\n\n{body}\n\n{solution}\n\n{closing}"
    if language == "roman_urdu":
        speech = speech.replace("Honorable Chair", "Mohtaram Chair").replace("Distinguished Delegates", "Mohtaram Delegates").replace("Thank you", "Shukriya")
        speech = "Mohtaram Chair, " + speech + "\n\n[ Roman Urdu Mix ]"
    return {"speech": speech}

@app.get("/poi")
def get_poi(topic: str = "General"):
    key = topic if topic in POI_BANK else "General"
    return {"topic": key, "questions": POI_BANK[key] + POI_BANK["General"][:1]}

@app.post("/position-paper")
def position_paper(country: str = Form(...), committee: str = Form(...), topic: str = Form(...)):
    info = COUNTRIES.get(country, {"stance": "Peace, development, cooperation", "allies": "All member states"})
    paper = f"""POSITION PAPER
Country: {country}
Committee: {committee}
Topic: {topic}

1. BACKGROUND
{topic} affects millions of people and threatens peace, development and human security. {country} believes the international community must act on evidence, not rhetoric.

2. COUNTRY POSITION
{country} stands for {info['stance']}. Our partners include {info['allies']}.

3. PROPOSED SOLUTIONS
a) Immediate action to stop harm and protect civilians.
b) A funded, transparent mechanism with clear responsibilities.
c) A review mechanism to report progress in six months.

4. CONCLUSION
{country} is ready to work with all delegations for a fair and practical solution.
"""
    return {"paper": paper}

@app.post("/signup")
def signup(name: str = Form(...), email: str = Form(...), city: str = Form("")):
    lead = {"name": name, "email": email, "city": city, "date": datetime.now().isoformat()}
    # On Vercel file system is read-only, so don't crash if can't save
    try:
        path = find_file("leads.json") or os.path.join(os.path.dirname(__file__), "leads.json")
        leads = []
        if os.path.exists(path):
            try:
                with open(path, encoding="utf-8") as f:
                    leads = json.load(f)
            except:
                leads = []
        leads.append(lead)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(leads, f, indent=2)
    except:
        pass
    return {"ok": True}

@app.get("/leads")
def get_leads():
    path = find_file("leads.json")
    if not path:
        return {"count": 0, "leads": []}
    with open(path, encoding="utf-8") as f:
        leads = json.load(f)
    return {"count": len(leads), "leads": leads}