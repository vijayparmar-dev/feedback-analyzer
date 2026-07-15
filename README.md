# Feedback Analyzer

A small app that uses Google Gemini to analyze customer reviews for sentiment, score, and theme. Paste in reviews through a Streamlit dashboard, and a FastAPI backend calls Gemini and saves the results to a local SQLite database.

## How it works

- **`api.py`** — FastAPI backend. Exposes `POST /analyze`, which sends a review to Gemini and returns a structured `label` (positive/negative/neutral), `score` (0-10), and `theme` (e.g. `product_quality`, `customer_service`).
- **`app.py`** — Streamlit frontend. Lets you paste reviews (one per line), sends each to the backend, and displays results plus a summary (average score, % positive, most common theme). Can save a batch to the database.
- **`database.py`** — SQLite helpers (`feedback.db`) for creating the table, saving results, and loading history.
- **`sample_review.txt`** — example reviews for quick testing.

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Create a `.env` file in the project root with your Gemini API key:

```
GEMINI_API_KEY=your_actual_key_here
```

Get a key at https://aistudio.google.com/apikey.

## Running

Start the backend (terminal 1):

```bash
uv run fastapi dev api.py
```

Start the frontend (terminal 2):

```bash
uv run streamlit run app.py
```

Open the Streamlit URL it prints, paste in some reviews (or use the lines from `sample_review.txt`), and click **Analyze**.

## Tech stack

- FastAPI + Pydantic — backend API and response schema validation
- google-genai — Gemini API client
- Streamlit — frontend dashboard
- SQLite — local persistence
