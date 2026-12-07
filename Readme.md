<div align="center">

<img src="logo.png" alt="GAVEL logo" width="120" />

# GAVEL

**Pakistan's MUN speech app. Speak like a Best Delegate.**

[![Live App](https://img.shields.io/badge/Live%20App-gavel--mun--theta.vercel.app-04122B?style=for-the-badge)](https://gavel-mun-theta.vercel.app/)
![Python](https://img.shields.io/badge/Python-FastAPI-04122B?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-04122B?style=for-the-badge)

</div>

---

GAVEL helps MUN beginners and Best Delegates write realistic speeches built on real data, not generic AI-generated text. It brings together country stances, POI practice, position papers, and real MUNs across Pakistan in one place.

**Live app:** https://gavel-mun-theta.vercel.app/

## What's New

- Fixed Vercel routing: no `vercel.json`, and a single backend in `api/index.py`
- Google Sheet leads tracking for every signup
- Speech Builder now supports **120-second** speeches
- Continue button always opens the app, even if the Google Sheet is slow
- Example name on the signup form is **Aina**; no personal name is pre-filled

## Features

### 1. Splash and Signup
A dark blue splash page with the GAVEL logo. Asks for name, Gmail, and city.

- The Continue button never blocks on the Google Sheet. It waits 3 seconds at most, then opens the app anyway.
- Skip for now also works.

### 2. Speech Builder
Pick a **country**, **committee**, and **topic**, then get a realistic speech in a **60**, **90**, or **120-second** format.

- English and Roman Urdu mix
- Built-in **Humanizer**, so the speech sounds like a real delegate and not a robot
- Structured as Opening, Body, 3 Solutions, Closing

### 3. POI Practice
Real Points of Information that chairs actually ask, covering **Climate**, **Cybersecurity**, **Refugees**, and **General** topics. Answers stay hidden until you click to reveal them, so you can practise answering tough questions on the floor.

### 4. Position Paper Generator
One-click position papers with Background, Country Position, Solutions, and Conclusion, ready to submit to your chair.

### 5. Real MUNs in Pakistan
A directory of MUNs in **Lahore, Islamabad, Karachi**, and other major cities, including LGS, LUMS, NUST, IBA, FAST, BNU, and more.

Dates and fees are shown only when they are known. When they aren't, GAVEL links to the official Instagram page or website and never shows made-up data.

> **Example:** LUMUN 23, Lahore, Jan 4-7, 2027. Delegate PKR 8,000, Delegation PKR 9,000, Private PKR 9,500.

### 6. Account and Dashboard
Track your MUN count, speeches made, and POIs practised on your journey from Beginner to Best Delegate. Your name is stored only on your own device (`localStorage`), so other users never see it.

### 7. Leads and Analytics
- Every signup (name, Gmail, city) is saved to a **Google Sheet** through Google Apps Script. It's free and needs no card.
- **Vercel Analytics** shows visitors and page views.
- The Google Sheet or AppSheet shows Total Entries, Unique Cities, and Latest Date, so you can see how many people have tried GAVEL.

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, FastAPI (single file: `api/index.py`) |
| Frontend | HTML, CSS, JavaScript (dark blue `#04122B` theme) |
| Deployment | Vercel (Hobby tier) |
| Leads | Google Sheets and Apps Script |
| Data | Real MUN data from official MUN pages |

## Project Structure

```
gavel-mun/
├── api/
│   └── index.py        # The only backend (Vercel entry, handles /api/index/*)
├── main_local.py       # Local-only copy, renamed so Vercel isn't confused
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
uvicorn main_local:app --reload
```

Then open **http://localhost:8000/** (or `/app`).

## Deploy to Vercel

```bash
git add -A
git commit -m "feat: update"
git push
```

Vercel deploys automatically on every push. The live site is at https://gavel-mun-theta.vercel.app/. Open the root `/`; no `/app` needed.

### Deployment notes

These are the problems that caused errors during setup, so check them first if something breaks.

1. **`python-multipart` must be in `requirements.txt`.** FastAPI's `Form()` needs it. Without it, Vercel shows `500 FUNCTION_INVOCATION_FAILED`.
2. **Do not add `vercel.json`.** Vercel routes using the rewritten destination path, so rewrites make FastAPI see `/api/index.py` instead of `/app` and return Not Found. The fix lives in `api/index.py`: a `BaseHTTPMiddleware` strips the `/api/index` and `/api/index.py` prefixes, and catch-all routes cover `/api/index`, `/api/index.py`, and `/app`.
3. **Do not keep `main.py` at the repo root.** Rename it to `main_local.py`. Two Python entry files confuse Vercel and cause Not Found errors.
4. **The frontend API base must be `window.location.origin + "/api/index"`**, not just the origin. Otherwise `/signup`, `/speech`, and `/poi` return 404.
5. **The Continue button must never block on the Sheet.** Use an `AbortController` with a 3-second timeout, save to `localStorage` first, then try the Sheet, then always open the app.

## Leads Setup (Google Sheet, free)

1. Create a sheet at [sheets.new](https://sheets.new) with this first row: `Name | Gmail | City | Date`
2. Go to **Extensions → Apps Script** and paste a `doPost()` function that appends `[name, email, city, new Date()]`.
3. Choose **Deploy → New deployment → Web app**. Set *Execute as* to **Me** and *Who has access* to **Anyone**, then deploy.
4. If Google shows "Google hasn't verified this app", click **Advanced → Go to Gavel (unsafe) → Allow**. It's your own code.
5. Copy the Web app URL (`https://script.google.com/macros/s/.../exec`).
6. Set it as `GOOGLE_SHEET_URL` in `api/index.py`.
7. Test it: open the live link in incognito, enter `Aina / test@gmail.com / Lahore`, click Continue, and check the Sheet for a new row.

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
- [x] Day 3: Position Paper, README, and launch on Vercel
- [x] Fixes: `python-multipart`, Vercel routing, Google Sheet leads, Aina example, Continue button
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