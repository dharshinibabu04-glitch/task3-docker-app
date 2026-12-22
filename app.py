"""Tiny web app for the Docker task: a page with a visit counter stored in PostgreSQL, and /health.

Settings come from environment variables (see the compose template). Run without Docker:
    pip install -r requirements.txt
    python app.py            then open http://localhost:8080/health
"""
import os

import psycopg
from flask import Flask

app = Flask(__name__)


def db_settings():
    return dict(host=os.environ.get("DB_HOST", "localhost"), port=int(os.environ.get("DB_PORT", "5432")),
                dbname=os.environ.get("DB_NAME", "app"), user=os.environ.get("DB_USER", "app"),
                password=os.environ.get("DB_PASSWORD", ""), connect_timeout=3)


@app.get("/health")
def health():
    return "ok", 200, {"Content-Type": "text/plain; charset=utf-8"}


@app.get("/")
def home():
    visits = "unknown (database not reachable yet)"
    try:
        with psycopg.connect(**db_settings()) as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS visits (id INT PRIMARY KEY, count BIGINT NOT NULL)")
            row = conn.execute("INSERT INTO visits (id, count) VALUES (1, 1) "
                               "ON CONFLICT (id) DO UPDATE SET count = visits.count + 1 RETURNING count").fetchone()
            visits = row[0]
    except psycopg.Error as err:
        app.logger.error("database error: %s", err)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>My container app</title></head>
<body style="font-family: system-ui, sans-serif; max-width: 40rem; margin: 3rem auto; padding: 0 1rem">
<h1>Hello from a container</h1><p>Visits: <strong>{visits}</strong></p>
<p>Stop and start the containers (docker compose down, then up): the count should continue.</p></body></html>"""


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
