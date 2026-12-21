FROM python:3.12-slim
WORKDIR /app
COPY app/backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Membuat user non-root dengan UID 10001
RUN useradd -m -u 10001 appuser && chown -R appuser:appuser /app
USER 10001
COPY app/backend /app/app/backend
EXPOSE 8000
CMD ["uvicorn", "app.backend.backend:app", "--host", "0.0.0.0", "--port", "8000"]