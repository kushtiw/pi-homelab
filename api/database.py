from datetime import datetime, timezone
from pathlib import Path

from sqlmodel import Field, SQLModel, create_engine

DB_PATH = Path(__file__).parent / "homelab.db"
engine = create_engine(f"sqlite:///{DB_PATH}")


class StoredFile(SQLModel, table=True):
    id: str = Field(primary_key=True)
    name: str
    content_type: str
    size: int
    uploaded_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


def create_tables():
    SQLModel.metadata.create_all(engine)

class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    password_hash: str


class UserCreate(SQLModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8, max_length=128)


class UserPublic(SQLModel):
    id: int
    username: str