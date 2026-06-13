FROM python:3.13-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000 \
    DATABASE_PATH=/data/notes.db \
    PYTHONPATH=/opt/venv/lib/python3.13/site-packages

COPY .venv /opt/venv
COPY . .

EXPOSE 5000

CMD ["/usr/local/bin/python3", "app.py"]
