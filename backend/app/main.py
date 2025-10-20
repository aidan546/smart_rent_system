from fastapi import FastAPI
from app.core.database import SessionLocal

app = FastAPI(
    title="Smart Rent System API",
    description="Backend API for Smart Rent platform (Landlords, Agents, Tenants)",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Smart Rent System API is running"}

@app.get("/test-db")
def test_db_connection():
    """Simple endpoint to test DB connection"""
    try:
        db = SessionLocal()
        db.execute("SELECT 1")
        return {"status": "success", "message": "Database connection is working!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        db.close()
