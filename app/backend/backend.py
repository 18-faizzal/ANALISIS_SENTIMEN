import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="UlasKu Backend API")

MODEL_SERVICE_URL = os.getenv("MODEL_SERVICE_URL", "http://127.0.0.1:8001/predict")

class ReviewRequest(BaseModel):
    texts: list[str]

ASPECT_KEYWORDS = {
    "Pengiriman": ["kirim", "pengiriman", "kurir", "lambat", "cepat", "sampai", "packing", "kemasan"],
    "Kualitas Produk": ["bagus", "jelek", "rusak", "kualitas", "bahan", "awet", "ori", "asli", "cacat"],
    "Harga": ["harga", "murah", "mahal", "worth", "diskon", "promo"],
    "Pelayanan": ["penjual", "seller", "respon", "ramah", "pelayanan", "admin", "cs"],
}

def detect_aspects(text: str) -> list[str]:
    text_lower = text.lower()
    detected = [
        aspect for aspect, keywords in ASPECT_KEYWORDS.items()
        if any(kw in text_lower for kw in keywords)
    ]
    return detected if detected else ["Umum"]

@app.post("/analyze")
def analyze_reviews(request: ReviewRequest):
    if not request.texts:
        raise HTTPException(status_code=400, detail="Daftar teks tidak boleh kosong.")
    try:
        resp = requests.post(
            MODEL_SERVICE_URL,
            json={"texts": request.texts},
            timeout=30
        )
        resp.raise_for_status()
        predictions = resp.json().get("predictions", [])
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gagal menghubungi model-service: {e}")

    results = []
    for text, pred in zip(request.texts, predictions):
        results.append({
            "text": text,
            "label": pred.get("label"),
            "score": pred.get("score"),
            "aspects": detect_aspects(text),
        })
    return {"results": results}

@app.get("/health")
def health_check():
    return {"status": "ok"}