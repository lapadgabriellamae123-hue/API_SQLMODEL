from sqlmodel import Field, SQLModel
from typing import Optional

# 1. Teacher Model (Primary Entity)
class Teacher(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    subject_specialty: str
    hire_year: int

# 2. Course Model (Relates to Teacher)
class Course(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    credits: float
    # Foreign key link to Teacher's ID
    teacher_id: Optional[int] = Field(default=None, foreign_key="teacher.id")

# 3. Student Model (Primary Entity)
class Student(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    first_name: str
    last_name: str
    enrollment_year: int
    # Note: For simplicity, we are not setting up a many-to-many relationship here.