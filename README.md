# Two Number Addition Service - Test Services

A small FastAPI backend plus a webpage that calls it over HTTP.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000

## API contract

`POST /api/add`

Request:
```json
{"a": 10, "b": 20}
```

Response:
```json
{"a": 10, "b": 20, "sum": 30}
```

Health check: `GET /health`

Interactive API documentation: `/docs`

## Public hosting

1. Create a Git repository and upload the contents of this folder.
2. Create an account with a Python/Docker hosting provider such as Render.
3. Create a new Web Service from the repository. The included `render.yaml` / `Dockerfile` supplies the deployment configuration.
4. After deployment, the provider gives you a public HTTPS URL, for example `https://YOUR-SERVICE.onrender.com`.
5. Share the webpage URL with users. The API endpoint to share with developers is `https://YOUR-SERVICE.onrender.com/api/add`.

Example external call:

```bash
curl -X POST "https://YOUR-SERVICE.onrender.com/api/add" \
  -H "Content-Type: application/json" \
  -d '{"a":10,"b":20}'
```

Replace `YOUR-SERVICE` with the actual hostname assigned by your hosting provider.

## Before production

This demo intentionally has no authentication, quotas, or abuse protection. If you are expose it publicly, add rate limiting and monitoring. Restrict `allow_origins` in `main.py` to your frontend's origin if you host the frontend separately. If the same service serves the webpage and API, same-origin requests work without broad CORS access.
