from pydantic import BaseModel

class SpyCatBase(BaseModel):
    name: str
    years_of_experience: int
    breed: str
    salary: float


class SpyCatCreate(SpyCatBase):
    pass


class SpyCatUpdate(BaseModel):
    salary: float


class SpyCatOut(SpyCatBase):
    id: int
    has_active_mission: bool

    class Config:
        orm_mode = True
