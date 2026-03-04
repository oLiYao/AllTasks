from fastapi import FastAPI, HTTPException

app = FastAPI(title="Users Service")


USERS = {
    1: {"id": 1, "email": "user1@example.com"},
    2: {"id": 2, "email": "user2@example.com"},
}


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.get("/users/{user_id}")
async def get_user(user_id: int):
    user = USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    return user

