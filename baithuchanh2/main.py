from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = [
    {
        "id": 1,
        "code": "SV001",
        "name": "Nguyen Van A",
        "email": "a@gmail.com",
        "age": 20
    },
    {
        "id": 2,
        "code": "SV002",
        "name": "Tran Thi B",
        "email": "b@gmail.com",
        "age": 22
    },
    {
        "id": 3,
        "code": "SV003",
        "name": "Le Van C",
        "email": "c@gmail.com",
        "age": 18
    }
]


class Student(BaseModel):
    code: str
    name: str = Field( min_length=1)
    email: str = Field(min_length=1)
    age: int = Field(gt=0)


@app.post("/students", status_code=201)
def create_student(student: Student):
    for item in students:
        if item["code"] == student.code:
            raise HTTPException(
                status_code=400,
                detail="Mã học viên đã tồn tại"
            )

    new_student = student.model_dump()
    new_student["id"] = len(students) + 1

    students.append(new_student)

    return {
        "message": "Thêm học viên thành công",
        "data": new_student
    }


@app.get("/students")
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):

    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            student for student in result
            if keyword in student["name"].lower()
            or keyword in student["code"].lower()
            or keyword in student["email"].lower()
        ]

    if min_age is not None:
        result = [student for student in result if student["age"] >= min_age]

    if max_age is not None:
        result = [student for student in result if student["age"] <= max_age]

    return result


@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    for index, item in enumerate(students):

        if item["id"] == student_id:

            for s in students:
                if s["code"] == student.code and s["id"] != student_id:
                    raise HTTPException(
                        status_code=400,
                        detail="Mã học viên đã tồn tại"
                    )

            students[index] = {
                "id": student_id,
                **student.model_dump()
            }

            return {
                "message": "Cập nhật học viên thành công",
                "data": students[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )


@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(students):

        if student["id"] == student_id:
            students.pop(index)

            return {
                "message": "Xóa học viên thành công"
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )