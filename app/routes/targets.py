from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..database.session import get_db
from ..crud import targets as crud
from ..schemas.targets import TargetOut, NotesUpdate

router = APIRouter()


@router.patch("/{target_id}/notes", response_model=TargetOut)
async def update_target_notes(
    target_id: int,
    notes_in: NotesUpdate,
    db: AsyncSession = Depends(get_db)
):
    if notes_in.notes is None:
        raise HTTPException(status_code=400, detail="Notes are required")
    
    target = await crud.update_target_notes(db, target_id, notes_in.notes)
    if not target:
        raise HTTPException(status_code=400, detail="Cannot update notes: target or mission completed")
    return target


@router.patch("/{target_id}/complete", response_model=TargetOut)
async def complete_target(
    target_id: int,
    db: AsyncSession = Depends(get_db)
):
    target = await crud.complete_target(db, target_id)
    if not target:
        raise HTTPException(status_code=400, detail="Target already completed or not found")
    return target