from fastapi import FastAPI, HTTPException, status
from sqlmodel import Session, select
from contextlib import asynccontextmanager

# Import unique models and database config
from new_models import Student, Teacher, Course
from new_database import create_db_and_tables, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initializes the database and tables upon startup."""
    print("Startup: Creating tables...")
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan, title="School Management API")

# --- 1. Teacher Endpoints (CRUD) ---

# C: Create Teacher
@app.post("/teachers/", response_model=Teacher)
def create_new_teacher(teacher: Teacher):
    with Session(engine) as session:
        session.add(teacher)
        session.commit()
        session.refresh(teacher)
        return teacher

# R: Read All Teachers
@app.get("/teachers/")
def read_all_teachers():
    with Session(engine) as session:
        teachers = session.exec(select(Teacher)).all()
        return teachers

# U: Update Teacher
@app.put("/teachers/{teacher_id}", response_model=Teacher)
def update_teacher(teacher_id: int, teacher_data: Teacher):
    with Session(engine) as session:
        db_teacher = session.get(Teacher, teacher_id)
        if not db_teacher:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Teacher not found")

        # Update attributes
        db_teacher.name = teacher_data.name
        db_teacher.subject_specialty = teacher_data.subject_specialty
        db_teacher.hire_year = teacher_data.hire_year
        
        session.add(db_teacher)
        session.commit()
        session.refresh(db_teacher)
        return db_teacher

# D: Delete Teacher
@app.delete("/teachers/{teacher_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_teacher(teacher_id: int):
    with Session(engine) as session:
        db_teacher = session.get(Teacher, teacher_id)
        if not db_teacher:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Teacher not found")
        
        session.delete(db_teacher)
        session.commit()
        return 
        
# --- 2. Course Endpoints (CRUD) ---

# C: Create Course
@app.post("/courses/", response_model=Course)
def create_new_course(course: Course):
    with Session(engine) as session:
        session.add(course)
        session.commit()
        session.refresh(course)
        return course

# R: Read Course by ID
@app.get("/courses/{course_id}")
def read_course_by_id(course_id: int):
    with Session(engine) as session:
        course = session.get(Course, course_id)
        if not course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        return course

# U: Update Course
@app.put("/courses/{course_id}")
def update_course(course_id: int, course_data: Course):
    with Session(engine) as session:
        db_course = session.get(Course, course_id)
        if not db_course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

        # Update attributes
        db_course.title = course_data.title
        db_course.credits = course_data.credits
        db_course.teacher_id = course_data.teacher_id
        
        session.add(db_course)
        session.commit()
        session.refresh(db_course)
        return db_course

# D: Delete Course
@app.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int):
    with Session(engine) as session:
        db_course = session.get(Course, course_id)
        if not db_course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        
        session.delete(db_course)
        session.commit()
        return 
        
# --- 3. Student Endpoints (CRUD) ---

# C: Create Student
@app.post("/students/", response_model=Student)
def create_new_student(student: Student):
    with Session(engine) as session:
        session.add(student)
        session.commit()
        session.refresh(student)
        return student

# R: Read All Students
@app.get("/students/")
def read_all_students():
    with Session(engine) as session:
        students = session.exec(select(Student)).all()
        return students

# U: Update Student
@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, student_data: Student):
    with Session(engine) as session:
        db_student = session.get(Student, student_id)
        if not db_student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

        # Update attributes
        db_student.first_name = student_data.first_name
        db_student.last_name = student_data.last_name
        db_student.enrollment_year = student_data.enrollment_year
        
        session.add(db_student)
        session.commit()
        session.refresh(db_student)
        return db_student

# D: Delete Student
@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    with Session(engine) as session:
        db_student = session.get(Student, student_id)
        if not db_student:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
        
        session.delete(db_student)
        session.commit()
        return