from fastapi import FastAPI
from database import SessionLocal, Doctor

app = FastAPI()

def map_issue_to_specialty(issue: str):
    issue = issue.lower()
    if "skin" in issue or "rash" in issue:
        return "Dermatologist"
    if "knee" in issue or "bone" in issue:
        return "Orthopedic"
    if "diabetes" in issue:
        return "Endocrinologist"
    return "General Physician"

@app.get("/search")
def search(issue: str, city: str, insurance: str):
    specialty = map_issue_to_specialty(issue)

    db = SessionLocal()
    doctors = db.query(Doctor).filter(
        Doctor.specialty == specialty,
        Doctor.city == city,
        Doctor.insurance == insurance
    ).all()

    return {
        "specialty": specialty,
        "doctors": doctors
    }
