from fastapi import APIRouter
from app.schemas.pipeline import PipelineCreate
from app.schemas.pipeline import PipelineCreate, PipelineUpdate
from fastapi import APIRouter, HTTPException

router = APIRouter()
pipelines = []
next_id = 1

@router.get("/")
def get_pipelines():
    return pipelines

@router.post("/")
def create_pipeline(pipeline: PipelineCreate):
    global next_id

    new_pipeline = {
        "id": next_id,
        "name": pipeline.name,
        "description": pipeline.description,
        "is_active": pipeline.is_active
    }

    next_id += 1
    pipelines.append(new_pipeline)

    return new_pipeline

@router.patch("/{pipeline_id}")
def update_pipeline(pipeline_id: int, update: PipelineUpdate):
    update_data = update.model_dump(exclude_unset=True)

    for pipeline in pipelines:
        if pipeline["id"] == pipeline_id:
            pipeline.update(update_data)
            return pipeline
    
    raise HTTPException(
        status_code=404,
        detail="Pipeline not found"
    )
    
    return {"message": "Pipeline not found"}

@router.delete("/{pipeline_id}")
def delete_pipeline(pipeline_id: int):
    for pipeline in pipelines:
        if pipeline["id"] == pipeline_id:
            pipelines.remove(pipeline)
            return {"message": "Pipeline deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Pipeline not found"
    )