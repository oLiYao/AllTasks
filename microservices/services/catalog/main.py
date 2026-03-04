from fastapi import FastAPI

app = FastAPI(title="Catalog Service")


ITEMS = [
    {"id": 1, "name": "Desk"},
    {"id": 2, "name": "Chair"},
]


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.get("/items")
async def list_items():
    return ITEMS

