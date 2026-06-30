from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int

@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    is_duplicated = any(
        e["student_id"] == enrollment.student_id and e["course_id"] == enrollment.course_id
        for e in enrollments
    )
    
    if is_duplicated:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student already registered this course"
        )
        
    new_id = enrollments[-1]["id"] + 1 if enrollments else 1
    new_enrollment = {
        "id": new_id,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    
    enrollments.append(new_enrollment)
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }