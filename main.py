from fastapi import FastAPI, Query

app = FastAPI(title="FastAPI Starter App", version="1.0.0")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Welcome to FastAPI"}


@app.get("/greet/{name}")
def greet_user(name: str) -> dict[str, str]:
    return {"greeting": f"Hello, {name}!"}

