from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..database.models import SpyCat
from ..schemas.spy_cats import SpyCatCreate, SpyCatUpdate
from ..utils.utils import validate_breed

async def get_spy_cats(db: AsyncSession) -> List[SpyCat]:
    result = await db.execute(select(SpyCat))

    return result.scalars().all()


async def get_spy_cat(db: AsyncSession, cat_id: int) -> Optional[SpyCat]:
    return await db.get(SpyCat, cat_id)


async def create_spy_cat(db: AsyncSession, cat: SpyCatCreate) -> Optional[SpyCat]:
    if not validate_breed(cat.breed):
        return None

    new_cat = SpyCat(
        name=cat.name,
        years_of_experience=cat.years_of_experience,
        breed=cat.breed,
        salary=cat.salary,
    )
    db.add(new_cat)
    await db.commit()
    await db.refresh(new_cat)

    return new_cat


async def update_spy_cat(db: AsyncSession, cat_id: int, cat_update: SpyCatUpdate) -> Optional[SpyCat]:
    cat = await db.get(SpyCat, cat_id)

    if not cat:
        return None
    
    cat.salary = cat_update.salary
    await db.commit()
    await db.refresh(cat)

    return cat


async def delete_spy_cat(db: AsyncSession, cat_id: int) -> bool:
    cat = await db.get(SpyCat, cat_id)

    if not cat:
        return False
    
    await db.delete(cat)
    await db.commit()

    return True