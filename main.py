from fastapi import FastAPI

from routers import projects

app = FastAPI()

app.include_router(projects.router)


@app.get("/")
def root():
    return {"message": "Hello World"}
