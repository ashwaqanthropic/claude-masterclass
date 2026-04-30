# Calorie Tracker App — Project Context

## What this is
A web app that lets users log meals, track daily calories, and search food by photo
using the Google Gemini Vision API.

## Stack
- Frontend: HTML, CSS, vanilla JavaScript (or React if preferred)
- Backend: Python + FastAPI
- Storage: SQLite (local) or upgrade to PostgreSQL for production
- Photo search: Google Gemini Vision API

## Key Features
1. Log a meal (name, calories, meal type: breakfast/lunch/dinner/snack)
2. View daily summary with progress bar toward calorie goal
3. Photo search — upload a food photo, Gemini identifies it and estimates calories

## Commands
- Install deps: `pip install fastapi uvicorn sqlite-utils google-generativeai`
- Run server: `uvicorn main:app --reload`
- Open app: http://localhost:8000

## API Keys needed
- `GEMINI_API_KEY` — get from https://aistudio.google.com

## File Structure
```
calorie-tracker/
├── CLAUDE.md
├── main.py          # FastAPI app + routes
├── database.py      # SQLite helpers
├── gemini.py        # Gemini Vision integration
└── static/
    ├── index.html
    ├── style.css
    └── app.js
```

## Notes
- Daily calorie goal defaults to 2000 kcal; make it user-configurable
- Gemini photo estimates are approximate — show a disclaimer
- Use prompt caching for Gemini calls if making many requests
