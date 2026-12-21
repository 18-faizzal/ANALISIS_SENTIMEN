import os
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000/analyze")

st.set_page_config(page_title="UlasKu - Analisis Sentimen", layout="centered")
st.title("UlasKu — Analisis Sentimen & Aspek")
st.write("Masukkan satu atau beberapa ulasan (satu ulasan per baris) untuk dianalisis.")

user_input = st.text_area(
    "Teks Ulasan",
    placeholder="Barangnya bagus banget, pengiriman cepat!\nKecewa, kemasan rusak dan lambat",
    height=150,
)

if st.button("Analisis Ulasan", type="primary"):
    texts = [line.strip() for line in user_input.splitlines() if line.strip()]
    if not texts:
        st.warning("Silakan masukkan minimal satu ulasan.")
    else:
        with st.spinner("Menganalisis ulasan..."):
            try:
                resp = requests.post(BACKEND_URL, json={"texts": texts}, timeout=30)
                resp.raise_for_status()
                results = resp.json().get("results", [])

                st.subheader("Hasil Analisis")
                for item in results:
                    label = item["label"]
                    score = round(item["score"] * 100, 2)
                    aspects = ", ".join(item["aspects"])
                    emoji = "✅" if label == "positive" else "❌" if label == "negative" else "ℹ️"

                    st.markdown(f"**{emoji} {label.upper()} ({score}%)** — *Aspek: {aspects}*")
                    st.write(f"> {item['text']}")
                    st.divider()
            except Exception as e:
                st.error(f"Gagal terhubung ke backend-api: {e}")