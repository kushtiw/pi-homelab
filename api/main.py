import shutil
from pathlib import Path
from uuid import uuid4, UUID

from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse

app = FastAPI(title="Pi Homelab File API")

UPLOAD_DIR = Path(__file__).parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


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
    return {
        "id": file_id,
        "filename": file.filename,
        "size": destination.stat().st_size,
    }


@app.get("/files/{file_id}")
def download_file(file_id: UUID):
    path = UPLOAD_DIR / str(file_id)               
    if not path.exists():
        raise HTTPException(status_code=404, detail="File not found") 
    return FileResponse(path)