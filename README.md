# pocketurl
A URL shortener service, built in different layers, for me to learn new things.

## Layers
1. [A very simple working URL shortener](docs/layer1.md): back end done, front end next.

## Run the back end
You need [uv](https://docs.astral.sh/uv/). It installs the packages the first time you run a command.

```bash
cd backend
uv run uvicorn app.main:app --reload
```

Then open http://localhost:8000/docs to try it. Links are saved in `backend/pocketurl.db`.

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
