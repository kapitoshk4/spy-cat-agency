from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from fastapi import HTTPException
from ..database.models import Mission, Target, SpyCat
from ..schemas.missions import MissionCreate


async def get_missions(db: AsyncSession) -> List[Mission]:
    result = await db.execute(
        select(Mission)
        .options(
            selectinload(Mission.targets),
            selectinload(Mission.cat)
        )
    )
    return result.scalars().all()


async def get_mission(db: AsyncSession, mission_id: int) -> Optional[Mission]:
    return await db.get(
        Mission,
        mission_id,
        options=[
            selectinload(Mission.targets),
            selectinload(Mission.cat),
        ]
    )


async def create_mission(db: AsyncSession, mission_data: MissionCreate) -> Mission:
    mission = Mission(completed=False)
    db.add(mission)
    await db.flush()

    for target_data in mission_data.targets:
        target = Target(
            mission_id=mission.id,
            name=target_data.name,
            country=target_data.country,
            notes=target_data.notes or "",
            complete=False
        )
        db.add(target)

    await db.commit()
    await db.refresh(mission, ["targets"])

    return mission


async def delete_mission(db: AsyncSession, mission_id: int) -> bool:
    mission = await db.get(
        Mission, 
        mission_id, 
        options=[selectinload(Mission.cat)]
    )

    if not mission:
        return False
    
    if mission.cat:
        mission.cat.has_active_mission = False
    
    await db.delete(mission)
    await db.commit()

    return True


async def assign_cat_to_mission(db: AsyncSession, mission_id: int, cat_id: int) -> Optional[Mission]:
    mission = await db.get(
        Mission,
        mission_id,
        options=[selectinload(Mission.targets)]
    )

    if not mission:
        return None

    cat = await db.get(SpyCat, cat_id)
    if not cat or cat.has_active_mission:
        raise HTTPException(status_code=400, detail="Cat is not available")

    mission.cat_id = cat_id
    cat.has_active_mission = True

    await db.commit()
    await db.refresh(cat)
    await db.refresh(mission, ["targets"])

    return mission