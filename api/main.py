from fastapi import FastAPI

app = FastAPI(title="Pi Homelab File API")


@app.get("/health")
def health():
    return {"status": "ok"}