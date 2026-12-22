# Task 3: Containerise an App with Docker

## Key Commands
- Build image: `docker build -t myapp .`
- Run container: `docker run -p 8080:8080 myapp`
- Start app + PostgreSQL: `docker compose up --build`
- Check running containers: `docker ps`
- Stop containers (keeps named volume): `docker compose down`

## Environment Setup
Copy `.env.example` to `.env` before running `docker compose up` (never commit real passwords or `.env`).

## Verification Notes
- Persistence test: Increment the visit counter, run `docker compose down && docker compose up -d`, and confirm the count persists via the `pgdata` named volume.
- Add a screenshot of the running app (`/health` returning `ok`) and `docker ps` output here once captured locally.
