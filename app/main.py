
import os

import psycopg
from fastapi import FastAPI, HTTPException

from app.routes.auth import router as auth_router

app = FastAPI(title="Verion API")
app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Verion API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def database_health():
    try:
        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                result = cur.fetchone()

        return {
            "database": "connected",
            "result": result[0]
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
