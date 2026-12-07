<div align="center">

<img src="logo.png" alt="GAVEL logo" width="120" />

# GAVEL

**Pakistan's MUN speech app. Speak like a Best Delegate.**

[![Live App](https://img.shields.io/badge/Live%20App-gavel--mun--theta.vercel.app-04122B?style=for-the-badge)](https://gavel-mun-theta.vercel.app/app)
![Python](https://img.shields.io/badge/Python-FastAPI-04122B?style=for-the-badge&logo=fastapi)
![License](https://img.shields.io/badge/License-MIT-04122B?style=for-the-badge)

</div>

---

GAVEL helps MUN beginners and Best Delegates write realistic speeches built on real data, not generic AI-generated text. It brings together country stances, POI practice, position papers, and real MUNs across Pakistan in one place.

**Live app:** https://gavel-mun-theta.vercel.app/app

## Features

### 1. Splash and Signup
A dark blue splash page with the GAVEL logo. Collects name, Gmail, and city. The design is clean and professional.

### 2. Speech Builder
Pick a **country**, **committee**, and **topic**, then get a realistic speech in a **60-second** or **90-second** format.

- English and Roman Urdu mix
- Built-in **Humanizer**, so the speech sounds like a real delegate and not a robot
- Structured as Opening, Body, 3 Solutions, Closing

### 3. POI Practice
Real Points of Information that chairs actually ask, covering **Climate**, **Cybersecurity**, **Refugees**, and **General** topics. Answers are hidden until you click to reveal them, so you can practise answering tough questions on the floor.

### 4. Position Paper Generator
One-click position papers with Background, Country Position, Solutions, and Conclusion, ready to submit to your chair.

### 5. Real MUNs in Pakistan
A directory of MUNs in **Lahore, Islamabad, Karachi**, and other major cities, including schools and universities such as LGS, LUMS, NUST, IBA, FAST, and BNU.

Dates and fees are shown only when they are known. When they aren't, GAVEL links to the official Instagram page or website and never shows made-up data.

> **Example:** LUMUN 23, Lahore, Jan 4-7, 2027. Delegate PKR 8,000, Delegation PKR 9,000, Private PKR 9,500.

### 6. Account and Dashboard
Track your MUN count, speeches made, and POIs practised on your journey from Beginner to Best Delegate.

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript (dark blue `#04122B` theme) |
| Deployment | Vercel (Hobby tier) |
| Data | Real MUN data from official MUN pages |

## Project Structure

```
gavel-mun/
├── api/
│   └── index.py        # Full FastAPI app (Vercel entry point)
├── main.py             # Local FastAPI app
├── index.html          # Frontend: splash and app
├── muns.py             # Real MUN data by city / school
├── logo.png            # GAVEL logo
├── requirements.txt    # fastapi, uvicorn, python-multipart
└── README.md
```

## Run Locally

```bash
git clone https://github.com/Suna1nacodes/gavel-mun.git
cd gavel-mun
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open **http://localhost:8000/app**.

## Deploy to Vercel

```bash
git add -A
git commit -m "feat: update"
git push
```

Vercel deploys automatically on every push.

> **Important:** `requirements.txt` must include `python-multipart`. FastAPI's `Form()` needs it, and without it Vercel shows a `500 FUNCTION_INVOCATION_FAILED` error.

## Why GAVEL?

Most MUN tools give you a generic ChatGPT speech. GAVEL gives you:

- A **real country stance**
- A **real structure**: Opening, Body, 3 Solutions, Closing
- **Real POIs** that chairs actually ask
- **Real MUNs** you can actually attend in Pakistan

Free first. Built for students, by a student.

## Roadmap

- [x] Day 1: Speech Builder and Humanizer
- [x] Day 2: 15 countries, timer, and POI Practice
- [x] Day 3: Position Paper, README, and launch
- [ ] User accounts and saved speeches
- [ ] School / campus MUN directory (all of Pakistan)
- [ ] Coach mode: feedback on your speech
- [ ] PDF export for Position Papers

## Contributing

Pull requests are welcome. Especially helpful:

- Add your MUN with an official link and a real date and fee
- Add new countries or committees
- Improve the POI bank

## License

MIT. Free to use for students.

---

<div align="center">

**Made for MUNers in Pakistan. Speak bold. Speak real.**

</div>