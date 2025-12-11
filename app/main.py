import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlalchemy.exc import OperationalError

from .database.session import engine, init_db
from .database.models import Base
from .routes import spy_cats, missions, targets

@asynccontextmanager
async def lifespan(app: FastAPI):
    for attempt in range(2):
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            print("Database connected and tables created!")
            break
        except (OperationalError, ConnectionRefusedError) as e:
            await asyncio.sleep(5)
            
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(spy_cats.router, prefix="/cats", tags=["Spy Cats"])
app.include_router(missions.router, prefix="/missions", tags=["Missions"])
app.include_router(targets.router, prefix="/targets", tags=["Targets"])
