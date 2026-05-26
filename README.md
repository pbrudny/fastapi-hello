# fastapi-hello

A minimal FastAPI app for ATA Builders Lab — use it to practice deploying Python web apps on Coolify.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check |
| GET | `/api/test` | Returns a random JSON payload |
| GET | `/docs` | Interactive API docs (Swagger UI) |

## Run locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Deploy on Coolify

1. Fork or connect this repo in Coolify
2. Set build pack to **Dockerfile**
3. Set port to **8000**
4. Assign your team subdomain as the domain
5. Deploy
