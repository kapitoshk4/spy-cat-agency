from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..database.session import get_db
from ..crud import spy_cats as crud
from ..schemas.spy_cats import SpyCatCreate, SpyCatUpdate, SpyCatOut

router = APIRouter()


@router.get("/", response_model=list[SpyCatOut])
async def list_spy_cats(db: AsyncSession = Depends(get_db)):
    return await crud.get_spy_cats(db=db)


@router.get("/{cat_id}/", response_model=SpyCatOut)
async def get_spy_cat(cat_id: int, db: AsyncSession = Depends(get_db)):
    cat = await crud.get_spy_cat(db=db, cat_id=cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Spy Cat not found")
    return cat


@router.post("/create/", response_model=SpyCatOut)
async def create_spy_cat(cat: SpyCatCreate, db: AsyncSession = Depends(get_db)):
    new_cat = await crud.create_spy_cat(db=db, cat=cat)
    if not new_cat:
        raise HTTPException(status_code=400, detail="Invalid breed")
    return new_cat


@router.patch("/update/{cat_id}/", response_model=SpyCatOut)
async def update_spy_cat(cat_id: int, cat_update: SpyCatUpdate, db: AsyncSession = Depends(get_db)):
    updated_cat = await crud.update_spy_cat(db=db, cat_id=cat_id, cat_update=cat_update)
    if not updated_cat:
        raise HTTPException(status_code=404, detail="Spy Cat not found")
    return updated_cat


@router.delete("/delete/{cat_id}/", response_model=dict)
async def delete_spy_cat(cat_id: int, db: AsyncSession = Depends(get_db)):
    success = await crud.delete_spy_cat(db=db, cat_id=cat_id)
    if not success:
        raise HTTPException(status_code=404, detail="Spy Cat not found")
    return {"message": "Spy Cat deleted"}
