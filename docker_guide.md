# Docker guide

## First run (single container)
    docker build -t myapp .
    docker run --rm -p 8080:8080 myapp
Open http://localhost:8080/health: you should see ok. The home page shows "database not reachable yet",
which is correct: there is no database until you use compose.

## With the database (compose)
    copy .env.example .env          (macOS / Linux: cp .env.example .env)
    docker compose up --build -d
    docker ps                       (both containers should be "Up"; screenshot this for your README)
    docker compose logs app         (the app's output)

## Persistence test (proves the named volume works)
1. Open http://localhost:8080 three times: Visits 1, 2, 3.
2. docker compose down, then docker compose up -d. Open the page again: Visits 4.
3. docker compose down -v (deletes the volume), then up -d: Visits starts again from 1.
Step 3 shows that the volume, not the container, kept the data.

## .dockerignore ideas
.git, .env, node_modules (Node.js), __pycache__ and .venv (Python), *.log, screenshots and other files the app
does not need. Smaller images build faster, and secrets never end up inside the image.

## Common problems
- "port is already allocated": something else uses 8080. Stop it, or map another port: -p 8081:8080.
- "connection refused" to the database: inside compose, use the service name (db) as the host, not localhost.
  Right after "up", PostgreSQL needs a few seconds to start: refresh the page.
- Docker Desktop on Windows needs WSL 2; if it does not start, run wsl --update in PowerShell.
- The postgres image changed its data folder in version 18. With postgres:18 or newer, check the image page
  for the right path before mounting the volume.
