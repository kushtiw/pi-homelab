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