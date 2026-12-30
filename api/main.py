import shutil
from pathlib import Path
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse
from sqlmodel import Session, select

from database import StoredFile, create_tables, engine

app = FastAPI(title="Pi Homelab File API")

UPLOAD_DIR = Path(__file__).parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
create_tables()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": "0.1.0"}


@app.post("/files", status_code=201)
def upload_file(file: UploadFile):
    file_id = str(uuid4())
    destination = UPLOAD_DIR / file_id
    with destination.open("wb") as out:
        shutil.copyfileobj(file.file, out)

    record = StoredFile(
        id=file_id,
        name=file.filename or "unnamed",
        content_type=file.content_type or "application/octet-stream",
        size=destination.stat().st_size,
    )
    with Session(engine) as session:
        session.add(record)
        session.commit()
        session.refresh(record)
    return record


@app.get("/files")
def list_files():
    with Session(engine) as session:
        return session.exec(select(StoredFile)).all()


@app.get("/files/{file_id}")
def download_file(file_id: UUID):
    with Session(engine) as session:
        record = session.get(StoredFile, str(file_id))

    path = UPLOAD_DIR / str(file_id)
    if record is None or not path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(path, filename=record.name, media_type=record.content_type)

@app.delete("/files/{file_id}", status_code=204)
def delete_file(file_id: UUID):
    with Session(engine) as session:
        record = session.get(StoredFile, str(file_id))
        if record is None:
            raise HTTPException(status_code=404, detail="File not found")
        session.delete(record)
        session.commit()

    path = UPLOAD_DIR / str(file_id)
    path.unlink(missing_ok=True)