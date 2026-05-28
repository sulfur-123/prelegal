# PreLegal FastAPI App

## Run locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Test locally

```bash
pytest
```

## Endpoints

- `GET /hello` -> `"Hello World"`
- `GET /status` -> `"Service is running"`
- `GET /version` -> `"v1.0.0"`

Swagger UI is available at `http://127.0.0.1:8000/docs`.
