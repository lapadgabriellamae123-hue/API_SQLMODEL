from sqlmodel import Session
from new_database import create_db_and_tables, engine
from new_models import Student, Teacher, Course

# --- Unique CREATE functions ---

def create_teacher(_name, _specialty, _year):
    with Session(engine) as session:
        teacher = Teacher(name=_name, subject_specialty=_specialty, hire_year=_year)
        session.add(teacher)
        session.commit()
        session.refresh(teacher)
        return teacher

def create_course(_title, _credits, _teacher_id):
    with Session(engine) as session:
        course = Course(title=_title, credits=_credits, teacher_id=_teacher_id)
        session.add(course)
        session.commit()
        session.refresh(course)
        return course

def create_student(_first, _last, _year):
    with Session(engine) as session:
        student = Student(first_name=_first, last_name=_last, enrollment_year=_year)
        session.add(student)
        session.commit()
        session.refresh(student)
        return student

# --- Main setup function ---

def main():
    print("Creating database and tables...")
    create_db_and_tables()

    print("Populating initial data...")
    
    # Create Teachers (ID 1 and 2)
    t1 = create_teacher('Ms. Smith', 'Math', 2018)
    t2 = create_teacher('Mr. Jones', 'Physics', 2021)

    # Create Courses, linking them to Teachers
    create_course('Algebra I', 3.0, t1.id)
    create_course('Calculus', 4.0, t1.id)
    create_course('Quantum Mechanics', 4.5, t2.id)

    # Create Students
    create_student('Alice', 'Johnson', 2023)
    create_student('Bob', 'Williams', 2024)
    create_student('Charlie', 'Brown', 2023)

    print("Initial data population complete.")

if __name__ == "__main__":
    main()