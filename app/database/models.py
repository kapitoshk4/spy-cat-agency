from sqlalchemy import String, Float, Text, DECIMAL, UniqueConstraint, Date, Integer, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


class SpyCat(Base):
    __tablename__ = "spy_cats"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    years_of_experience: Mapped[int] = mapped_column(Integer, nullable=False)
    breed: Mapped[str] = mapped_column(String(100), nullable=False)
    salary: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
    has_active_mission: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    missions = relationship("Mission", back_populates="cat")

class Mission(Base):
    __tablename__ = "missions"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    cat_id: Mapped[int] = mapped_column(Integer, ForeignKey("spy_cats.id"), nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, nullable=False)
    
    cat = relationship("SpyCat", back_populates="missions")
    targets = relationship("Target", back_populates="mission", cascade="all, delete-orphan")


class Target(Base):
    __tablename__ = "targets"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    mission_id: Mapped[int] = mapped_column(Integer, ForeignKey("missions.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    country: Mapped[str] = mapped_column(String(100), nullable=False)
    notes: Mapped[str] = mapped_column(Text, nullable=True)
    complete: Mapped[bool] = mapped_column(Boolean, nullable=False)

    mission = relationship("Mission", back_populates="targets")
