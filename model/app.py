import os
import time
import torch
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

# Mengatur jumlah thread inferensi (penting untuk eksperimen OS nanti)
NUM_THREADS = int(os.getenv("TORCH_NUM_THREADS", "1"))
torch.set_num_threads(NUM_THREADS)

MODEL_PATH = os.getenv("MODEL_PATH", "./model/saved_model")

app = FastAPI(title="UlasKu Model Service")

# Metrik Prometheus
REQUEST_COUNT = Counter("model_requests_total", "Total request inferensi", ["status"])
PREDICTION_LATENCY = Histogram("model_inference_latency_seconds", "Latency inferensi")
SENTIMENT_DIST = Counter("model_prediction_label_total", "Distribusi label prediksi", ["label"])

tokenizer = None
model = None

@app.on_event("startup")
def load_model():
    global tokenizer, model
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
    model.eval()

class PredictRequest(BaseModel):
    texts: List[str]

@app.get("/healthz")
def healthz():
    return {"status": "alive"}

@app.get("/ready")
def ready():
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Model belum siap")
    return {"status": "ready"}

@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.post("/predict")
def predict(req: PredictRequest):
    start = time.perf_counter()
    try:
        inputs = tokenizer(req.texts, padding=True, truncation=True, max_length=256, return_tensors="pt")
        with torch.no_grad():
            logits = model(**inputs).logits
            probs = torch.nn.functional.softmax(logits, dim=-1)
        
        results = []
        id2label = model.config.id2label
        for prob in probs:
            pred_id = torch.argmax(prob).item()
            label = id2label[pred_id]
            score = round(prob[pred_id].item(), 4)
            SENTIMENT_DIST.labels(label=label).inc()
            results.append({"label": label, "score": score})

        REQUEST_COUNT.labels(status="success").inc()
        PREDICTION_LATENCY.observe(time.perf_counter() - start)
        return {"predictions": results}
    except Exception as e:
        REQUEST_COUNT.labels(status="error").inc()
        raise HTTPException(status_code=500, detail=str(e))