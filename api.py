from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
client = genai.Client()

app = FastAPI()

class Review(BaseModel):
    text: str

class Analysis(BaseModel):
    label: str
    score: int
    theme: str

@app.post("/analyze")
def analyze(review: Review):
    if not review.text.strip():
        raise HTTPException(status_code=400, detail="Review text must not be empty.")

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=(
                "Analyze the following review and return a JSON object with the label (positive, negative, or neutral), a score (0-10), and a theme (e.g., 'product_quality', 'customer_service').",
                review.text,
            ),
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=Analysis,
            ),
        )
    except errors.APIError as e:
        raise HTTPException(status_code=502, detail=f"Gemini API error: {e.message}")

    if response.parsed is None:
        raise HTTPException(status_code=502, detail="Gemini returned a response that didn't match the expected format.")

    return response.parsed
