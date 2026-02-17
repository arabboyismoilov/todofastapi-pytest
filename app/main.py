from fastapi import FastAPI
from app.apis import auth_api, todos_api
from logging_config import setup_logging

setup_logging()

app = FastAPI()


@app.get("/health", tags=['Health'])
def handle_hello():
    return {
        "status": "ok"
    }


app.include_router(auth_api.router)
app.include_router(todos_api.router)


