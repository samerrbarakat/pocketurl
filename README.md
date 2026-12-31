# pocketurl
A URL shortener service, built in different layers, for me to learn new things.

## Layers
1. [A very simple working URL shortener](docs/layer1.md): done.

## Run it
You need [uv](https://docs.astral.sh/uv/). It installs the packages the first time you run a command.

```bash
cd backend
uv run uvicorn app.main:app --reload
```

Then open http://localhost:8000 and paste a URL. The API can be tried at http://localhost:8000/docs.

The back end also serves the page in `frontend/`, so there is nothing else to start. Links are saved in `backend/pocketurl.db`.

## Run the tests
```bash
cd backend
uv run pytest
```

## Settings
Optional environment variables:

| Name | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | SQLite file in `backend/` | Which database to use |
| `BASE_URL` | `http://localhost:8000` | Start of every short link |
