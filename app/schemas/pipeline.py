from pydantic import BaseModel


class PipelineCreate(BaseModel):
    name: str
    description: str
    is_active: bool = True


class PipelineUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    is_active: bool | None = None