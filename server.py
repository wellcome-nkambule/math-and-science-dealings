import os
import random
from datetime import datetime, timezone
from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from sympy import simplify
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./math_science_dealings.db")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

app = FastAPI(title="Math and Science Dealings API")
TUTOR_ADMIN_PIN = os.getenv("TUTOR_ADMIN_PIN", "1234")


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    phone = Column(String, unique=True, nullable=False)
    grade = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class Topic(Base):
    __tablename__ = "topics"
    id = Column(Integer, primary_key=True)
    grade = Column(Integer, nullable=False)
    subject = Column(String, nullable=False)
    name = Column(String, nullable=False)


class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    marks = Column(Integer, default=4)
    prompt = Column(String, nullable=False)
    answer_type = Column(String, default="algebraic")
    correct_answer = Column(String, nullable=False)
    hints = Column(JSON, default=list)
    full_solution = Column(String, nullable=False)


class StudentMastery(Base):
    __tablename__ = "student_mastery"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    mastery_score = Column(Float, default=0.5)
    attempts = Column(Integer, default=0)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def seed_sample_questions():
    db = SessionLocal()
    if db.query(Topic).count() == 0:
        samples = [
            (
                8,
                "Mathematics",
                "Algebraic Expressions",
                3,
                "Simplify: 3(2x - 4) + 5x",
                "algebraic",
                "11*x - 12",
                [
                    "Multiply 3 into the bracket (2x - 4) first.",
                    "Add the like x-terms together.",
                ],
                "3(2x - 4) + 5x = 6x - 12 + 5x = 11x - 12",
            ),
            (
                9,
                "Mathematics",
                "Linear Equations",
                4,
                "Solve for x: 4x - 7 = 2x + 9",
                "numeric",
                "8",
                [
                    "Subtract 2x from both sides.",
                    "Add 7 to both sides, then divide by 2.",
                ],
                "4x - 2x = 9 + 7 -> 2x = 16 -> x = 8",
            ),
            (
                10,
                "Physical Sciences",
                "Mechanics (Kinematics)",
                4,
                "A car accelerates from rest at 3 m/s^2 for 4 seconds. Calculate its final velocity in m/s.",
                "numeric",
                "12",
                [
                    "Use the equation of motion: vf = vi + a*t",
                    "Since it starts from rest, vi = 0.",
                ],
                "vf = vi + a*t = 0 + (3)(4) = 12 m/s",
            ),
            (
                10,
                "Mathematics",
                "Factorization",
                3,
                "Factorize fully: x^2 - 9",
                "algebraic",
                "(x - 3)*(x + 3)",
                [
                    "Recognize this as a difference of two squares: a^2 - b^2.",
                    "Square root of 9 is 3.",
                ],
                "x^2 - 9 = (x - 3)(x + 3)",
            ),
            (
                11,
                "Physical Sciences",
                "Newton's Second Law",
                5,
                "A 5 kg box is pushed with a net horizontal force of 20 N. Calculate its acceleration in m/s^2.",
                "numeric",
                "4",
                [
                    "Apply Newton's Second Law: F_net = m * a",
                    "Rearrange for acceleration: a = F_net / m",
                ],
                "F_net = m * a -> 20 = 5 * a -> a = 4 m/s^2",
            ),
        ]
        for grade, subj, tname, marks, prompt, atype, ans, hints, sol in samples:
            t = Topic(grade=grade, subject=subj, name=tname)
            db.add(t)
            db.flush()
            db.add(
                Question(
                    topic_id=t.id,
                    marks=marks,
                    prompt=prompt,
                    answer_type=atype,
                    correct_answer=ans,
                    hints=hints,
                    full_solution=sol,
                )
            )
        db.commit()
    db.close()


seed_sample_questions()

TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


def clean_math_input(raw: str) -> str:
    if "=" in raw:
        raw = raw.split("=")[-1]
    return raw.strip().replace("^", "**")


def grade_answer(student_ans: str, correct_ans: str, answer_type: str) -> bool:
    s_clean = clean_math_input(student_ans)
    c_clean = clean_math_input(correct_ans)

    if answer_type == "algebraic":
        try:
            s_expr = parse_expr(s_clean, transformations=TRANSFORMATIONS)
            c_expr = parse_expr(c_clean, transformations=TRANSFORMATIONS)

            if "*" in c_clean and "*" not in str(s_expr):
                return False

            return simplify(s_expr - c_expr) == 0
        except Exception:
            return s_clean.replace(" ", "").lower() == c_clean.replace(" ", "").lower()

    if answer_type == "numeric":
        try:
            num_only = "".join(ch for ch in s_clean if ch.isdigit() or ch in ".-")
            return abs(float(num_only) - float(c_clean)) <= 0.05
        except ValueError:
            return False

    return s_clean.lower() == c_clean.lower()


class StudentLogin(BaseModel):
    name: str
    phone: str
    grade: int


class SubmitAttempt(BaseModel):
    student_id: int
    question_id: int
    submitted_answer: str
    hints_used: int = 0


class AdminQuestionCreate(BaseModel):
    pin: str
    grade: int
    subject: str
    topic_name: str
    marks: int = 4
    prompt: str
    answer_type: str = "algebraic"
    correct_answer: str
    hints: list[str] = []
    full_solution: str


@app.get("/")
def home():
    return FileResponse("study.html")


@app.get("/admin")
def admin_page():
    return FileResponse("admin.html")


@app.post("/students/login")
def login_or_register(payload: StudentLogin, db: Session = Depends(get_db)):
    clean_phone = payload.phone.strip()
    student = db.query(Student).filter(Student.phone == clean_phone).first()
    if not student:
        student = Student(name=payload.name.strip(), phone=clean_phone, grade=payload.grade)
        db.add(student)
        db.commit()
        db.refresh(student)
    else:
        student.grade = payload.grade
        db.commit()
    return {"student_id": student.id, "name": student.name, "grade": student.grade}


@app.get("/practice/student/{student_id}")
def get_student_question(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    topics = db.query(Topic).filter(Topic.grade == student.grade).all()
    if not topics:
        raise HTTPException(status_code=404, detail="No topics yet for this grade")
    scored = []
    for t in topics:
        m = (
            db.query(StudentMastery)
            .filter(StudentMastery.student_id == student.id, StudentMastery.topic_id == t.id)
            .first()
        )
        scored.append((m.mastery_score if m else 0.5, t))
    scored.sort(key=lambda x: x[0])
    lowest = scored[0][0]
    chosen_topic = random.choice([t for s, t in scored if s == lowest])
    q = random.choice(db.query(Question).filter(Question.topic_id == chosen_topic.id).all())
    return {
        "student_name": student.name,
        "grade": student.grade,
        "subject": chosen_topic.subject,
        "topic_name": chosen_topic.name,
        "current_mastery": round(lowest * 100),
        "question_id": q.id,
        "marks": q.marks,
        "prompt": q.prompt,
        "total_hints": len(q.hints),
    }


@app.get("/questions/{question_id}/hint/{step}")
def get_hint(question_id: int, step: int, db: Session = Depends(get_db)):
    q = db.query(Question).filter(Question.id == question_id).first()
    if not q or step < 1 or step > len(q.hints):
        raise HTTPException(status_code=404, detail="Hint not found")
    return {"hint_number": step, "total_hints": len(q.hints), "hint": q.hints[step - 1]}


@app.post("/attempts/submit")
def submit_answer(payload: SubmitAttempt, db: Session = Depends(get_db)):
    q = db.query(Question).filter(Question.id == payload.question_id).first()
    if not q:
