from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..database.session import get_db
from ..crud import missions as crud
from ..schemas.missions import MissionCreate, MissionOut

router = APIRouter()


@router.get("/", response_model=list[MissionOut])
async def list_missions(db: AsyncSession = Depends(get_db)):
    return await crud.get_missions(db=db)


@router.get("/{mission_id}/", response_model=MissionOut)
async def get_mission(mission_id: int, db: AsyncSession = Depends(get_db)):
    mission = await crud.get_mission(db=db, mission_id=mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission


@router.post("/create/", response_model=MissionOut)
async def create_mission(mission: MissionCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_mission(db=db, mission_data=mission)


@router.delete("/delete/{mission_id}/", response_model=dict)
async def delete_mission(mission_id: int, db: AsyncSession = Depends(get_db)):
    success = await crud.delete_mission(db=db, mission_id=mission_id)
    if not success:
        raise HTTPException(status_code=400, detail="Mission cannot be deleted")
    return {"message": "Mission deleted"}


@router.post("/{mission_id}/assign_cat/", response_model=MissionOut)
async def assign_cat(mission_id: int, cat_id: int, db: AsyncSession = Depends(get_db)):
    mission = await crud.assign_cat_to_mission(db=db, mission_id=mission_id, cat_id=cat_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission or Cat not found")
    return mission
