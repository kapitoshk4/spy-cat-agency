from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from ..database.models import Mission, Target


async def update_target_notes(db: AsyncSession, target_id: int, notes: str) -> Optional[Target]:
    target = await db.get(
        Target,
        target_id,
        options=[selectinload(Target.mission)]
    )
    
    if not target:
        return None
    
    if target.complete or target.mission.completed:
        return None
    
    target.notes = notes
    await db.commit()
    await db.refresh(target)
    return target


async def complete_target(db: AsyncSession, target_id: int) -> Optional[Target]:
    target = await db.get(
        Target,
        target_id,
        options=[
            selectinload(Target.mission).selectinload(Mission.targets),
            selectinload(Target.mission).joinedload(Mission.cat),
        ]
    )
    
    if not target or target.complete:
        return None
    
    target.complete = True
    
    if all(t.complete for t in target.mission.targets):
        target.mission.completed = True
        if target.mission.cat:
            target.mission.cat.has_active_mission = False

    await db.commit()

    await db.refresh(target)
    await db.refresh(target.mission)

    return target