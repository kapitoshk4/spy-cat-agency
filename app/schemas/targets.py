from pydantic import BaseModel
from typing import Optional


class TargetBase(BaseModel):
    name: str
    country: str
    notes: Optional[str] = ""
    complete: bool = False


class TargetCreate(TargetBase):
    pass


class TargetUpdate(BaseModel):
    notes: Optional[str] = None
    complete: Optional[bool] = None

class NotesUpdate(BaseModel):
    notes: str

class TargetOut(TargetBase):
    id: int

    class Config:
        orm_mode = True
