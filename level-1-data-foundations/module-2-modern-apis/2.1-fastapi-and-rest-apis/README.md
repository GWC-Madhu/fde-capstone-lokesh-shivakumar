# Level 1 — Topic 2.1: Product CRUD REST API

A simple FastAPI service with in-memory product storage. Python 3.10+ required.

## How to run (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:PRODUCT_API_KEY = Read-Host "Enter a local API key"
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs. Expand an endpoint, click Try it out, enter the same key in the `x-api-key` header field and execute. Do not commit your key.

For Linux/macOS use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, `read -rs PRODUCT_API_KEY; export PRODUCT_API_KEY` (Bash), then `.venv/bin/python -m uvicorn main:app --reload`.

## Example request body

```json
{"name":"Keyboard","category":"Electronics","price":500,"quantity":10}
```

## Endpoints

| Method | Path | Success |
|---|---|---|
| POST | /products | 201 |
| GET | /products?category=Electronics | 200 |
| GET | /products/{product_id} | 200 |
| PUT | /products/{product_id} | 200 |
| DELETE | /products/{product_id} | 204 |

Missing product: 404. Invalid input: 422. Invalid/missing key: 401. Key not configured: 503. PUT replaces all product fields.

## Tasks

- [x] Path and query parameters implemented
- [x] Pydantic validation implemented
- [x] Dependency injection implemented
- [x] CORS middleware implemented
- [x] CRUD endpoints implemented
- [ ] Run locally and verify all endpoints yourself
- [ ] Capture API docs screenshot for submission (hide API key)

## Testing

Run `.\.venv\Scripts\python.exe -m unittest -v` in PowerShell (or `.venv/bin/python -m unittest -v` on Linux/macOS). Tests use generated temporary keys. Included test-results.log records development-environment tests; regenerate locally if required.

## Limitations

Data resets on restart. Use one worker for this learning demo; shared in-memory state is not designed for concurrent production writes. Authentication is a simple shared API key, not production identity management. CORS permits localhost:3000 only. No database or external service required.
