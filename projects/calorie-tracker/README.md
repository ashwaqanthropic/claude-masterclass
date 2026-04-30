# Calorie Tracker App

A web app to log meals, track daily calories, and identify food from photos using Google Gemini.

## Quick Start

```bash
# 1. Install dependencies
pip install fastapi uvicorn sqlite-utils google-generativeai python-multipart

# 2. Set your Gemini API key
export GEMINI_API_KEY=your_key_here

# 3. Start the server
uvicorn main:app --reload

# 4. Open in browser
open http://localhost:8000
```

## Features

- Log meals with name, calories, and meal type
- Daily calorie summary with goal tracking
- Upload a food photo to auto-identify and estimate calories (Gemini Vision)
- View meal history by date

## Module Reference

This project is covered in **Module 7: Building Apps with Claude Code**.

Key lessons:
- Claude.md file setup & Best Practices
- Connect Google Gemini API for photo search
- Design improvement with front-end design skill
