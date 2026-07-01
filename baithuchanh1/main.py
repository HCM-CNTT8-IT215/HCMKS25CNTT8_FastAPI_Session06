from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CoursesCreate(BaseModel):
    code: str
    name: str = Field(min_length=1, strip_whitespace=True)
    duration: int = Field(gt=0)
    fee: int = Field(gt=0)

@app.get("/courses")
def get_courses():
    return courses

@app.get("/courses/{course_id}")
def get_courses_by_id(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            return {
                "status": "success",
                "message": "Lay khoa hoc thanh cong",
                "data": i
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Ko tim thay san pham"
    )


@app.post("/courses", status_code= status.HTTP_201_CREATED)
def create_courses(course: CoursesCreate):
    for i in courses:
        if i["code"] == course.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Khoa hoc da ton tai."
            )
    
    new_courses = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_courses)

    return {
        "status": "success",
        "message": "Tao moi san pham thanh cong",
        "data": new_courses
    }

@app.delete("/courses/{course_id}")
def delete_courses(course_id : int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            del courses[index]

            return {
                "status": "success",
                "message": "xoa san pham thanh cong"
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="ko tim thay san pham"
        )


@app.put("/courses/{course_id}")
def put_course(course_id: int, course: CoursesCreate):
    for item in courses:
        if item["id"] == course_id:
            item["code"] = course.code
            item["name"] = course.name
            item["duration"] = course.duration
            item["fee"] = course.fee

            return {
                "status": "success",
                "message": "Cap nhat khoa hoc thanh cong.",
                "data": item
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Ko tim thay khoa hoc"
    )