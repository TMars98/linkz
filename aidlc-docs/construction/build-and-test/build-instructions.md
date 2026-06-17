# Build Instructions

## Prerequisites
- **Language/Runtime**: Python 3.9+ (verified on Python 3.13)
- **Dependencies**: see `requirements.txt` (fastapi, uvicorn, jinja2, python-multipart, httpx, pytest)
- **Environment Variables**: `LINKZ_DB_PATH` (optional) — path to the SQLite file (defaults to `links.db`)
- **System Requirements**: any OS with Python; negligible memory/disk

## Build Steps

### 1. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. "Build"
This is an interpreted Python app — there is no compile step. Installing dependencies is the build.

### 4. Verify Build Success
```bash
python -c "import app.main; print('app import OK')"
```
- **Expected Output**: `app import OK`
- **Artifacts**: none compiled; the runnable app is `app.main:app`

## Troubleshooting
- **`ModuleNotFoundError`**: ensure the virtualenv is activated and `pip install -r requirements.txt` completed.
- **`python-multipart` error on form POST**: confirm `python-multipart` is installed (it is in `requirements.txt`).
