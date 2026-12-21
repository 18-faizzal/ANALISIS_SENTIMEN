FROM python:3.12-slim
WORKDIR /app
COPY model/requirements.txt .
RUN pip install --no-cache-dir --default-timeout=100 torch --index-url https://download.pytorch.org/whl/cpu \
    && pip install --no-cache-dir --default-timeout=100 -r requirements.txt
# Membuat user non-root dengan UID 10001
RUN useradd -m -u 10001 appuser && chown -R appuser:appuser /app
USER 10001
COPY model /app/model
EXPOSE 8001
CMD ["uvicorn", "model.app:app", "--host", "0.0.0.0", "--port", "8001"]