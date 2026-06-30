from app.core.lifespan import lifespan
from fastapi import FastAPI
from uvicorn import run


app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    run(app, host="0.0.0.0", port=8000)