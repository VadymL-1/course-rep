FROM python:3.12-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN adduser -D appuser \
    && mkdir /data \
    && chown appuser:appuser /data
USER appuser

WORKDIR /data

EXPOSE 8000

CMD ["gunicorn", "--pythonpath", "/app", "--bind", "0.0.0.0:8000", "--workers", "1", "app:app"]