from fastapi import FastAPI
import os
import psycopg2

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Render deployment test successful!"}

@app.get("/db-check")
def check_db():
    try:
        conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        return {"status": "Database connection successful!"}
    except Exception as e:
        return {"status": "Database connection failed", "error": str(e)}
