import os
from dotenv import load_dotenv
from fastapi import FastAPI
from sqlalchemy import create_engine, text

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])
app = FastAPI(title="Campus Data API")


@app.get("/at-risk") # just basic
def at_risk():
    with engine.connect() as conn:
        rows = conn.execute(text("SELECT * FROM at_risk_students")).mappings().all()
    return [dict(r) for r in rows]

@app.get("/students")
def student_data():
    with engine.connect() as conn:
        rows = conn.execute(
            text("SELECT reg_no, name FROM students")
        ).mappings().all()

    return [dict(row) for row in rows]
@app.get("/")
def home():
    return {"message": "Campus Data API","docs":"/docs","endpoints":["/at-risk","/students"]}

@app.get("/attendance")
def attendance_summary():
    query = """
        SELECT s.reg_no, s.name,
               ROUND(100.0 * SUM(CASE WHEN a.status = 'P' THEN 1 ELSE 0 END)
                     / COUNT(a.status), 1) AS attendance_pct
        FROM attendance a
        JOIN students s ON s.reg_no = a.reg_no
        GROUP BY s.reg_no, s.name
        ORDER BY s.reg_no
    """
    with engine.connect() as conn:
        rows = conn.execute(text(query)).mappings().all()
    return [dict(r) for r in rows]