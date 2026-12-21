FROM python:3.12-slim
WORKDIR /app
COPY app/frontend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Membuat user non-root dengan UID 10001
RUN useradd -m -u 10001 appuser && chown -R appuser:appuser /app
USER 10001
COPY app/frontend /app/app/frontend
EXPOSE 8501
CMD ["streamlit", "run", "app/frontend/frontend.py", "--server.port=8501", "--server.address=0.0.0.0"]