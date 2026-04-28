from fastapi import FastAPI

from api import projects

app = FastAPI()

app.include_router(projects.router)


@app.get("/ping")
def root():
    return {"message": "pong!"}
