FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencies first, so this layer is cached when only the code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Run as a non-root user; /data holds students.csv and must be writable
RUN useradd --create-home appuser \
    && mkdir /data \
    && chown appuser:appuser /data
USER appuser

# app.py uses the relative path "students.csv", so it is created in /data
WORKDIR /data

EXPOSE 8000

# One worker: parallel processes writing the same CSV could lose data
CMD ["gunicorn", "--pythonpath", "/app", "--bind", "0.0.0.0:8000", "--workers", "1", "app:app"]
