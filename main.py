from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import student_repo

app = FastAPI()

base_path = "/api"


class Student(BaseModel):
    name: str = Field(..., min_length=3, max_length=15)
    course: str = Field(..., min_length=3, max_length=15)
    fee: float | int = Field(..., gt=0)


@app.get(f"{base_path}/students")
def get_all_students():
    return student_repo.get_students()


@app.post(f"{base_path}/students")
def add_student(student: Student):
    return student_repo.insert_student(student)

@app.put(f"{base_path}/students/{{student_id}}/update")
def update_student(student_id: int, student: Student):
    return student_repo.update_student(student_id, student)


@app.delete(f"{base_path}/student/{{student_id}}/delete")
def delete_student(student_id: int):
    result = student_repo.delete_student(student_id)

    if not result["success"]:
        raise HTTPException(status_code=404, detail="Student not found")

    return result
