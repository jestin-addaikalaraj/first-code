from fastapi import FastAPI
from pydantic import BaseModel
class Student(BaseModel):
    id: int
    name: str
class updateStudent(BaseModel):
        name: str

app = FastAPI()

students = [
    {"id": 1, "name": "Jestin"},
    {"id": 2, "name": "Arun"},
    {"id": 3, "name": "Kavin"},
    {"id": 4, "name": "Rahul"}
]

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        
        if student["id"] == student_id:
            return {"student": student}

    return {"error": "Student not found"}
@app.post("/students")
def create_student(student: Student):

    students.append(student.dict())

    return {
        "message": "Student created successfully",
        "student": student
    }
@app.put("/students/{student_id}")
def update (student_id: int, updated_student: updateStudent):

    for student in students:

        if student["id"] == student_id:

            student["name"] = updated_student.name

            return {
                "message": "Student updated successfully",
                "student": student
            }
    return {"error": "Student not found"} 
@app .delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            return {"message": "Student deleted successfully"}

    return {"error": "Student not found"}