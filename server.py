import os
import random
from datetime import datetime, timezone
from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey, create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from sympy import simplify
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

from past_papers_g11 import PAST_PAPERS_G11, EXAM_PAPERS_P1


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./math_science_dealings.db")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

app = FastAPI(title="Math and Science Dealings API")
os.makedirs("static/papers", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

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
    notes = Column(String, default="")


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
try:
    with engine.begin() as conn:
        conn.execute(text("ALTER TABLE topics ADD COLUMN notes VARCHAR DEFAULT '';"))
except Exception:
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
def seed_sample_questions():
    db = SessionLocal()
    try:
        topics_data = [
            (11, "Physical Sciences", "1. Vectors in Two Dimensions",
             "• A vector has magnitude (size) and direction.\n• Choose positive direction: Right (+), Up (+).\n• Components at angle θ to horizontal: Fx = F·cos(θ), Fy = F·sin(θ).\n• Resultant: R = √(Rx² + Ry²) and tan(θ) = |Ry| / |Rx|.",
             [
                 (3, "Three horizontal forces act on a block: 1,5 N right, 1,5 N right, and 2 N left. Calculate the magnitude of the resultant force in N.", "numeric", "1", ["Take right as positive (+).", "Rx = 1.5 + 1.5 - 2."], "Rx = 1,5 + 1,5 - 2 = 1 N to the right."),
                 (4, "A force of 40 N in the positive x-direction acts simultaneously with a force of 30 N in the positive y-direction. Calculate the magnitude of the resultant force in N.", "numeric", "50", ["Forces are perpendicular: R = √(Rx² + Ry²).", "R = √(40² + 30²)."], "R = √(40² + 30²) = √2500 = 50 N"),
                 (4, "A force of 250 N acts at 30° above the positive x-axis. Calculate the magnitude of its vertical component (Fy) in N.", "numeric", "125", ["Use Fy = F·sin(θ).", "Fy = 250 × sin(30°)."], "Fy = 250 × sin(30°) = 125 N upwards"),
             ]),
            (11, "Physical Sciences", "2. Newton's Laws & Gravitation",
             "• Newton 1st Law: Object stays at rest or constant velocity unless a net force acts (Inertia).\n• Newton 2nd Law: F_net = m·a.\n• Friction: fs(max) = μs·N and fk = μk·N. Incline: Fg∥ = mg·sin(θ), Fg⊥ = mg·cos(θ).\n• Universal Gravitation: F = G·m1·m2 / d² (G = 6,67 × 10⁻¹¹).",
             [
                 (4, "A box on a flat surface experiences a normal force of 30 N and μs = 0,34. Calculate the maximum static frictional force in N.", "numeric", "10.2", ["Use fs(max) = μs × N.", "Multiply 0,34 by 30."], "fs(max) = (0,34)(30) = 10,2 N"),
                 (5, "A 10 kg box on a table is pulled with a horizontal force of 32 N while friction of 7 N opposes it. Calculate its acceleration in m/s².", "numeric", "2.5", ["F_net = 32 - 7 = 25 N.", "a = F_net / m = 25 / 10."], "F_net = 32 - 7 = 25 N -> a = 25 / 10 = 2,5 m/s²"),
                 (4, "Two masses attract with a gravitational force of 10 N. If the distance between their centres is halved, what is the new force in N?", "numeric", "40", ["F ∝ 1/d².", "Halving d multiplies F by 2² = 4."], "F_new = 10 × 4 = 40 N"),
             ]),
            (11, "Physical Sciences", "5. Geometrical Optics",
             "• Law of Reflection: θi = θr (measured from the normal).\n• Refractive Index: n = c / v (c = 3,00 × 10⁸ m/s).\n• Snell's Law: n1·sin(θ1) = n2·sin(θ2).\n• Critical Angle: sin(θc) = n2 / n1 (when going from higher n to lower n).",
             [
                 (3, "A light ray strikes a mirror at 25° to the surface. Calculate the angle of reflection (from the normal) in degrees.", "numeric", "65", ["Measure from the normal (90° to surface).", "θi = 90° - 25°."], "θi = 90° - 25° = 65°, so θr = 65°."),
                 (4, "Light travels from air (n1 = 1,00) into a liquid at θ1 = 53° and refracts at θ2 = 37°. Calculate the refractive index n2 (to 2 decimal places).", "numeric", "1.33", ["Use n1·sin(θ1) = n2·sin(θ2).", "n2 = sin(53°) / sin(37°)."], "n2 = sin(53°) / sin(37°) = 1,33"),
                 (4, "Calculate the critical angle (in degrees) for light travelling from water (n1 = 1,33) into air (n2 = 1,00).", "numeric", "48.8", ["sin(θc) = n2 / n1 = 1,00 / 1,33.", "θc = sin⁻¹(0,7519)."], "θc = sin⁻¹(1,00 / 1,33) = 48,8°"),
             ]),
            (11, "Physical Sciences", "6. 2D and 3D Wavefronts",
             "• Wavefront: Imaginary line joining points in phase.\n• Huygens' Principle: Every point on a wavefront acts as a source of secondary wavelets.\n• Diffraction ∝ λ / w (longer wavelength λ or narrower slit w = MORE diffraction).",
             [
                 (3, "A single slit of width 2,0 × 10⁻⁶ m is illuminated by light of wavelength 5,0 × 10⁻⁷ m. Calculate the ratio λ / w.", "numeric", "0.25", ["Divide λ by w.", "(5,0 × 10⁻⁷) / (2,0 × 10⁻⁶)."], "λ / w = (5,0 × 10⁻⁷) / (2,0 × 10⁻⁶) = 0,25"),
                 (3, "If light through a slit changes from 475 nm to 650 nm, by what factor does λ/w increase? (Round to 2 decimal places)", "numeric", "1.37", ["Divide 650 by 475.", "650 / 475."], "650 / 475 = 1,37"),
             ]),
            (11, "Physical Sciences", "9. Electrostatics",
             "• Coulomb's Law: F = k·Q1·Q2 / r² (k = 9,0 × 10⁹ N·m²·C⁻²). Do not substitute charge signs into F.\n• Electric Field Strength: E = F / q and E = k·Q / r² (in N·C⁻¹).",
             [
                 (4, "Two charges exert a force of 5 N on each other. If the distance between them is tripled, what is the new force in N? (2 decimal places)", "numeric", "0.56", ["F ∝ 1 / r².", "Divide 5 N by 3² = 9."], "F_new = 5 / 9 = 0,56 N"),
                 (4, "Calculate the electric field strength (in N/C) at a distance of 0,3 m from a +5 nC (5 × 10⁻⁹ C) point charge.", "numeric", "500", ["Use E = k·Q / r².", "E = (9,0 × 10⁹)(5 × 10⁻⁹) / (0,3)²."], "E = 45 / 0,09 = 500 N·C⁻¹"),
             ]),
            (11, "Physical Sciences", "10. Electromagnetism",
             "• Right-Hand Rule: Thumb = conventional current, curled fingers = magnetic field.\n• Magnetic Flux: Φ = B·A·cos(θ) (in Wb).\n• Faraday's Law: Induced emf ε = -N·(ΔΦ / Δt) (in Volts).",
             [
                 (4, "A 5-turn coil of area 0,25 m² sits perpendicular (θ = 0°) to a magnetic field that increases from 0,5 T to 1,0 T in 10 s. Calculate the induced emf in V.", "numeric", "0.0625", ["ε = N · A · (Bf - Bi) / Δt.", "5 × 0,25 × 0,5 / 10."], "ε = 5 × 0,25 × 0,5 / 10 = 0,0625 V"),
                 (4, "A uniform magnetic field of 5 T passes vertically through a horizontal surface of area 0,68 m² (θ = 0°). Calculate the magnetic flux in Wb.", "numeric", "3.4", ["Φ = B·A·cos(0°).", "5 × 0,68 × 1."], "Φ = 5 × 0,68 = 3,4 Wb"),
             ]),
            (11, "Physical Sciences", "11. Electric Circuits",
             "• Ohm's Law: R = V / I.\n• Series: Rs = R1 + R2 + ... | Parallel: 1/Rp = 1/R1 + 1/R2 + ...\n• Power: P = V·I = I²·R = V² / R (in W) | Energy: E = P·t (in J).",
             [
                 (3, "Three resistors of 10 Ω, 4 Ω, and 3 Ω are connected in series to a 34 V battery. Calculate the current in Amperes.", "numeric", "2", ["Rs = 10 + 4 + 3 = 17 Ω.", "I = V / Rs = 34 / 17."], "Rs = 17 Ω -> I = 34 / 17 = 2 A"),
                 (4, "Two resistors of 4 Ω and 12 Ω are connected in parallel. Calculate their equivalent resistance in Ohms.", "numeric", "3", ["1/Rp = 1/4 + 1/12 = 4/12.", "Rp = 12 / 4."], "1/Rp = 4/12 -> Rp = 3 Ω"),
                 (4, "A 240 V kettle has a power rating of 1500 W. Calculate the resistance of its heating element in Ohms.", "numeric", "38.4", ["R = V² / P.", "R = 240² / 1500."], "R = 57600 / 1500 = 38,4 Ω"),
             ]),
            (11, "Chemistry (Paper 2)", "3. Atomic Combinations",
             "• Covalent Bond: Sharing of valence electron pairs between non-metal atoms.\n• VSEPR Shapes: Linear (AX₂), Bent/Angular (AX₂E₂, e.g. H₂O), Trigonal Planar (AX₃), Trigonal Pyramidal (AX₃E, e.g. NH₃), Tetrahedral (AX₄, e.g. CH₄).\n• Electronegativity Difference (ΔEN): 0 = Non-polar covalent; 0,1–2,0 = Polar covalent; >2,1 = Ionic.\n• Symmetrical molecules with polar bonds (like CO₂ and CCl₄) are NON-POLAR overall.",
             [
                 (3, "Calculate the electronegativity difference between Hydrogen (2,1) and Oxygen (3,5).", "numeric",
                  "1.4", ["Subtract the smaller electronegativity from the larger one.", "3,5 - 2,1."],
                  "ΔEN = 3,5 - 2,1 = 1,4 (strong polar covalent bond)."),
                 (3, "Use VSEPR theory to state the molecular shape of ammonia (NH₃).", "text", "trigonal pyramidal",
                  ["Nitrogen has 3 bonding pairs and 1 lone pair (AX₃E).",
                   "The lone pair pushes the 3 H atoms downward into a pyramid."],
                  "Trigonal pyramidal (general formula AX₃E: 3 bonding pairs + 1 lone pair)."),
                 (3, "State whether a carbon dioxide (CO₂) molecule is polar or non-polar.", "text", "non-polar",
                  ["CO₂ is linear and completely symmetrical (O=C=O).",
                   "The two equal bond dipoles cancel each other out."],
                  "Non-polar (although C=O bonds are polar, the linear shape is symmetrical)."),
             ]),
            (11, "Chemistry (Paper 2)", "4. Intermolecular Forces",
             "• Interatomic (intramolecular) forces hold atoms together inside a molecule; Intermolecular forces (IMFs) act between molecules.\n• Types of IMFs: Ion-dipole (salt in water), Hydrogen bonding (H bonded to N, O, or F), Dipole-dipole (polar molecules), Induced dipole / London forces (non-polar molecules).\n• Stronger IMFs = higher boiling/melting point, higher viscosity, and slower evaporation.",
             [
                 (3, "Name the strongest type of intermolecular force present between water (H₂O) molecules.", "text",
                  "hydrogen bonding",
                  ["Water has H atoms covalently bonded directly to highly electronegative Oxygen atoms.",
                   "This is a special, strong type of dipole-dipole force."], "Hydrogen bonding (or hydrogen bonds)."),
                 (3, "Name the only intermolecular force found between non-polar methane (CH₄) molecules.", "text",
                  "induced dipole", ["Methane is tetrahedral and non-polar.",
                                     "Non-polar molecules only have temporary/momentary dipoles."],
                  "Induced dipole forces (also accepted: London forces / dispersion forces)."),
             ]),
            (11, "Chemistry (Paper 2)", "7. Ideal Gases",
             "• Convert Celsius to Kelvin: T(K) = T(°C) + 273.\n• Boyle's Law (constant T): p₁V₁ = p₂V₂ | Charles' Law (constant p): V₁/T₁ = V₂/T₂ | Gay-Lussac (constant V): p₁/T₁ = p₂/T₂.\n• General Gas Equation: p₁V₁/T₁ = p₂V₂/T₂.\n• Ideal Gas Equation: pV = nRT (SI units required: p in Pa, V in m³, T in K, R = 8,314 J·K⁻¹·mol⁻¹).",
             [
                 (4,
                  "A sample of helium occupies 160 cm³ at 100 kPa. If the pressure is lowered to 80 kPa at constant temperature, calculate the new volume in cm³.",
                  "numeric", "200", ["Use Boyle's Law: p₁V₁ = p₂V₂.", "(100)(160) = (80)V₂."],
                  "V₂ = (100 × 160) / 80 = 200 cm³"),
                 (4, "Convert a temperature of 27 °C into Kelvin (K).", "numeric", "300",
                  ["Use T(K) = T(°C) + 273.", "27 + 273."], "T = 27 + 273 = 300 K"),
                 (5,
                  "2 moles of O₂ gas occupy 0,025 m³ at a temperature of 313 K. Calculate the pressure in Pascals (Pa) using R = 8,314 J·K⁻¹·mol⁻¹.",
                  "numeric", "208182.56", ["Use pV = nRT rearranged as p = nRT / V.", "p = (2 × 8,314 × 313) / 0,025."],
                  "p = (2 × 8,314 × 313) / 0,025 = 5204,564 / 0,025 = 208 182,56 Pa"),
             ]),
            (11, "Chemistry (Paper 2)", "8. Quantitative Aspects of Chemical Change",
             "• Moles: n = m / M | Molar gas volume at STP: V = 22,4 × n (in dm³).\n• Concentration: C = n / V (in mol·dm⁻³; divide cm³ by 1000 for dm³).\n• Titration: (C_a · V_a) / n_a = (C_b · V_b) / n_b.\n• % Yield = (actual yield / theoretical yield) × 100 | % Purity = (mass of pure compound / mass of sample) × 100.",
             [
                 (3, "Calculate the volume (in dm³) occupied by 2,3 mol of hydrogen gas (H₂) at STP.", "numeric",
                  "51.52", ["At STP, 1 mol of gas occupies 22,4 dm³.", "Multiply 2,3 mol by 22,4."],
                  "V = 22,4 × 2,3 = 51,52 dm³"),
                 (4,
                  "25 cm³ of 0,2 mol·dm⁻³ HCl neutralises 15 cm³ of NaOH (1:1 mole ratio). Calculate the concentration of NaOH in mol·dm⁻³ (round to 2 decimal places).",
                  "numeric", "0.33", ["Use Ca·Va / na = Cb·Vb / nb with na = 1 and nb = 1.", "(0,2 × 25) = Cb × 15."],
                  "Cb = (0,2 × 25) / 15 = 5 / 15 = 0,33 mol·dm⁻³"),
                 (4,
                  "A 5 g impure shell sample contains 2,7 g of pure CaCO₃. Calculate the percentage purity of the shell.",
                  "numeric", "54",
                  ["% purity = (mass of pure compound / total sample mass) × 100.", "(2,7 / 5) × 100."],
                  "% purity = (2,7 / 5) × 100 = 54%"),
             ]),
            (11, "Chemistry (Paper 2)", "12. Energy and Chemical Change",
             "• Bond breaking absorbs energy; bond forming releases energy.\n• Heat of Reaction: ΔH = E_products - E_reactants.\n• Exothermic: Releases heat (ΔH < 0, negative). Endothermic: Absorbs heat (ΔH > 0, positive).\n• Activation Energy (Ea): Minimum energy needed to start a reaction (E_activated_complex - E_reactants).",
             [
                 (3,
                  "In a reaction, the energy of the reactants is 45 kJ and the energy of the products is 10 kJ. Calculate ΔH in kJ.",
                  "numeric", "-35", ["Use ΔH = E_products - E_reactants.", "10 - 45."],
                  "ΔH = 10 kJ - 45 kJ = -35 kJ (exothermic)"),
                 (3,
                  "If the reactants have 45 kJ of energy and the activated complex has 103 kJ of energy, calculate the activation energy in kJ.",
                  "numeric", "58", ["Activation energy = E(activated complex) - E(reactants).", "103 - 45."],
                  "Ea = 103 kJ - 45 kJ = 58 kJ"),
             ]),
            (11, "Chemistry (Paper 2)", "13. Acids, Bases & Redox Reactions",
             "• Brønsted-Lowry: Acid = proton (H⁺) donor; Base = proton (H⁺) acceptor. Ampholyte (e.g. H₂O, HCO₃⁻) can act as both.\n• Acid + Metal Hydroxide -> Salt + H₂O | Acid + Metal Carbonate -> Salt + H₂O + CO₂.\n• Redox (OIL RIG): Oxidation Is Loss of electrons (oxidation number increases); Reduction Is Gain (oxidation number decreases).",
             [
                 (3, "Determine the oxidation number of sulfur (S) in the sulfate ion (SO₄²⁻).", "numeric", "6",
                  ["Oxygen has an oxidation number of -2 (4 × -2 = -8).", "x + (-8) = -2."],
                  "x + 4(-2) = -2 -> x - 8 = -2 -> x = +6"),
                 (3, "Determine the oxidation number of nitrogen (N) in ammonia (NH₃).", "numeric", "-3",
                  ["Hydrogen has an oxidation number of +1 (3 × +1 = +3).", "x + 3 = 0."], "x + 3(+1) = 0 -> x = -3"),
             ]),
            (11, "Chemistry (Paper 2)", "14. The Lithosphere",
             "• Lithosphere: Solid outermost shell of the Earth (crust + upper mantle).\n• Ore: Rock containing valuable minerals profitable to mine.\n• Gold Extraction (Cyanidation): Crushed ore + NaCN + O₂ + H₂O oxidises gold into solution; Zinc dust is then added to precipitate pure gold (reduction).",
             [
                 (2,
                  "What is the name given to a volume of rock that contains valuable minerals profitable for mining?",
                  "text", "ore",
                  ["It is a 3-letter word starting with 'o'.", "Examples include gold-bearing rock or hematite."],
                  "Ore"),
                 (3, "Which metal dust is added to a gold-cyanide solution to displace and precipitate pure gold?",
                  "text", "zinc",
                  ["This metal acts as a reducing agent to replace gold in solution.", "Its chemical symbol is Zn."],
                  "Zinc (Zn)"),
             ]),
        ]

        for grade, subj, tname, notes, questions in topics_data:
            topic = db.query(Topic).filter(Topic.grade == grade, Topic.subject == subj, Topic.name == tname).first()
            if not topic:
                topic = Topic(grade=grade, subject=subj, name=tname, notes=notes)
                db.add(topic)
                db.flush()
            else:
                topic.notes = notes

            all_questions = questions + PAST_PAPERS_G11.get(tname, [])
            valid_prompts = {prompt for _, prompt, _, _, _, _ in all_questions}

            db.query(Question).filter(
                Question.topic_id == topic.id,
                ~Question.prompt.in_(valid_prompts)
            ).delete(synchronize_session=False)

            for marks, prompt, atype, ans, hints, sol in all_questions:
                exists = db.query(Question).filter(Question.topic_id == topic.id, Question.prompt == prompt).first()
                if not exists:
                    db.add(
                        Question(
                            topic_id=topic.id,
                            marks=marks,
                            prompt=prompt,
                            answer_type=atype,
                            correct_answer=ans,
                            hints=hints,
                            full_solution=sol,
                        )
                    )
                else:
                    exists.marks = marks
                    exists.answer_type = atype
                    exists.correct_answer = ans
                    exists.hints = hints
                    exists.full_solution = sol

        db.commit()
    finally:
        db.close()

seed_sample_questions()
TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


def clean_math_input(raw: str) -> str:
    if "=" in raw:
        raw = raw.split("=")[-1]
    replacements = {
        "^": "**",
        "²": "**2",
        "³": "**3",
        "⁻¹": "**(-1)",
        "⁻²": "**(-2)",
        "×": "*",
        "÷": "/",
        "−": "-",
        "√": "sqrt",
        "π": "pi",
        "·": "*",
    }
    for old, new in replacements.items():
        raw = raw.replace(old, new)
    return raw.strip()


def normalize_chem_text(raw: str) -> str:
    subscripts = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9"}
    for old, new in subscripts.items():
        raw = raw.replace(old, new)
    return " ".join(raw.strip().lower().split())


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
            num_only = "".join(ch for ch in s_clean.replace(",", ".") if ch.isdigit() or ch in ".-")
            return abs(float(num_only) - float(c_clean)) <= 0.05
        except ValueError:
            return False
    return normalize_chem_text(student_ans) == normalize_chem_text(correct_ans)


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
    hints: list[str] = list()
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



@app.get("/exam-papers/p1")
def get_p1_exam_papers(db: Session = Depends(get_db)):
    structured = {}
    for topic_name, papers in EXAM_PAPERS_P1.items():
        topic = db.query(Topic).filter(Topic.grade == 11, Topic.name == topic_name).first()
        if not topic:
            continue
        paper_list = list()
        for p in papers:
            q_items = list()
            for marks, prompt, atype, ans, hints, sol in p["questions"]:
                db_q = db.query(Question).filter(Question.topic_id == topic.id, Question.prompt == prompt).first()
                if db_q:
                    q_items.append({
                        "question_id": db_q.id,
                        "marks": db_q.marks,
                        "prompt": db_q.prompt,
                        "total_hints": len(db_q.hints),
                    })
            paper_list.append({
                "paper_id": p["paper_id"],
                "title": p["title"],
                "image_url": p["image_url"],
                "youtube_url": p["youtube_url"],
                "questions": q_items,
            })
        structured[topic_name] = {
            "subject": topic.subject,
            "papers": paper_list,
        }
    return {"papers_by_topic": structured}

@app.get("/topics/{grade}")
def list_topics(grade: int, db: Session = Depends(get_db)):
    topics = db.query(Topic).filter(Topic.grade == grade).order_by(Topic.id).all()
    return {"topics": [{"id": t.id, "subject": t.subject, "name": t.name} for t in topics]}


@app.get("/practice/student/{student_id}")
def get_student_question(student_id: int, exclude_id: int | None = None, topic_id: int | None = None,
                         db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    if topic_id:
        chosen_topic = db.query(Topic).filter(Topic.id == topic_id).first()
        if not chosen_topic:
            raise HTTPException(status_code=404, detail="Topic not found")
        m = db.query(StudentMastery).filter(StudentMastery.student_id == student.id,
                                            StudentMastery.topic_id == chosen_topic.id).first()
        lowest = m.mastery_score if m else 0.5
    else:
        topics = db.query(Topic).filter(Topic.grade == student.grade).all()
        if not topics:
            raise HTTPException(status_code=404, detail="No topics yet for this grade")
        scored = list()
        for t in topics:
            m = db.query(StudentMastery).filter(StudentMastery.student_id == student.id,
                                                StudentMastery.topic_id == t.id).first()
            scored.append((m.mastery_score if m else 0.5, t))
        scored.sort(key=lambda x: x[0])
        lowest = scored[0][0]
        chosen_topic = random.choice([t for s, t in scored if s == lowest])
    questions = db.query(Question).filter(Question.topic_id == chosen_topic.id).all()
    if exclude_id and len(questions) > 1:
        questions = [q for q in questions if q.id != exclude_id]
    q = random.choice(questions)
    return {
        "student_name": student.name,
        "grade": student.grade,
        "subject": chosen_topic.subject,
        "topic_name": chosen_topic.name,
        "topic_notes": chosen_topic.notes,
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
        raise HTTPException(status_code=404, detail="Question not found")
    is_correct = grade_answer(payload.submitted_answer, q.correct_answer, q.answer_type)
    m = db.query(StudentMastery).filter(StudentMastery.student_id == payload.student_id,
                                        StudentMastery.topic_id == q.topic_id).first()
    if not m:
        m = StudentMastery(student_id=payload.student_id, topic_id=q.topic_id, mastery_score=0.5, attempts=0)
        db.add(m)
    m.attempts += 1
    if is_correct:
        m.mastery_score = min(1.0, round(m.mastery_score + max(0.05, 0.15 - payload.hints_used * 0.04), 2))
        rec = "Awesome! Your personal mastery score climbed."
    else:
        m.mastery_score = max(0.0, round(m.mastery_score - 0.12, 2))
        rec = "Check the step-by-step memo below and try another one."
    m.updated_at = datetime.now(timezone.utc)
    db.commit()
    return {
        "is_correct": is_correct,
        "new_mastery_score": m.mastery_score,
        "recommendation": rec,
        "full_solution": q.full_solution,
    }


@app.post("/admin/questions")
def admin_add_question(payload: AdminQuestionCreate, db: Session = Depends(get_db)):
    if payload.pin != TUTOR_ADMIN_PIN:
        raise HTTPException(status_code=401, detail="Invalid Tutor PIN")
    topic = db.query(Topic).filter(Topic.grade == payload.grade, Topic.subject == payload.subject,
                                   Topic.name.ilike(payload.topic_name.strip())).first()
    if not topic:
        topic = Topic(grade=payload.grade, subject=payload.subject, name=payload.topic_name.strip())
        db.add(topic)
        db.flush()
    q = Question(
        topic_id=topic.id,
        marks=payload.marks,
        prompt=payload.prompt.strip(),
        answer_type=payload.answer_type,
        correct_answer=payload.correct_answer.strip(),
        hints=payload.hints,
        full_solution=payload.full_solution.strip(),
    )
    db.add(q)
    db.commit()
    db.refresh(q)
    return {"question_id": q.id, "topic_name": topic.name}


@app.get("/admin/progress")
def admin_student_progress(pin: str, db: Session = Depends(get_db)):
    if pin != TUTOR_ADMIN_PIN:
        raise HTTPException(status_code=401, detail="Invalid Tutor PIN")
    records = db.query(StudentMastery).all()
    results = list()
    for r in records:
        student = db.query(Student).filter(Student.id == r.student_id).first()
        topic = db.query(Topic).filter(Topic.id == r.topic_id).first()
        if student and topic:
            results.append(
                {
                    "student_name": student.name,
                    "phone": student.phone,
                    "grade": student.grade,
                    "subject": topic.subject,
                    "topic_name": topic.name,
                    "mastery_percent": round(r.mastery_score * 100),
                    "attempts": r.attempts,
                    "updated_at": r.updated_at.isoformat() if r.updated_at else None,
                }
            )
    return {"progress": results}
