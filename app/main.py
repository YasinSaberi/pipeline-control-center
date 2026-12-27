from fastapi import FastAPI
from app.routers.pipelines import router

app = FastAPI(
    title="Pipeline Control Center",
    description="An API for managing and monitoring data pipelines.",
    version="0.1.0",
)

app.include_router(router, prefix="/pipelines")

@app.get("/")
def root():
    return {"message": "Pipeline Control Center API"}