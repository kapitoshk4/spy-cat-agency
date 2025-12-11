from pydantic import BaseModel, Field
from typing import List, Optional
from .targets import TargetCreate

class MissionBase(BaseModel):
    completed: bool = False


class MissionCreate(MissionBase):
    targets: List[TargetCreate] = Field(..., min_items=1, max_items=3)


class MissionAssignCat(BaseModel):
    cat_id: int


class MissionOut(MissionBase):
    id: int
    cat_id: Optional[int] = None
    targets: List[TargetCreate]

    class Config:
        orm_mode = True
