from pydantic import BaseModel

class TaskCreate(BaseModel):
    id:str
    title:str
    description:str | None
    completed:bool

class TaskResponse(BaseModel):
    id:int
    title:str
    descriptiohn:str | None
    completed:bool

    model_config = {"from_attributes":True}