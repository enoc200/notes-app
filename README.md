# Notes Keeper App

Dockerized Flask + SQLite notes app for adding, searching, and deleting notes.

## Features

- Add notes
- Delete notes
- Search notes

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

## Run with Docker

```bash
docker compose up --build
```

Open `http://127.0.0.1:5000`.

## Useful Commands

Start the app in the background:

```bash
docker compose up -d --build
```

Watch container logs:

```bash
docker compose logs -f
```

Check running containers:

```bash
docker compose ps
```

Restart the app:

```bash
docker compose restart flask-app
```

Open a shell inside the app container:

```bash
docker compose exec flask-app sh
```

Stop the app:

```bash
docker compose down
```

