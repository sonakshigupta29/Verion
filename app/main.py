from fastapi import FastAPI

app = FastAPI(title="Event Attendance API")

@app.get("/health")
def health():
    return {"status": "ok"}