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
from past_papers_g11_math import PAST_PAPERS_MATH_G11, EXAM_PAPERS_MATH_G11
from syllabus_g11 import TOPIC_VIDEOS
from syllabus_g10 import TOPIC_VIDEOS_G10, TOPICS_DATA_G10
from past_papers_g10 import PAST_PAPERS_G10, EXAM_PAPERS_G10
from past_papers_g10_math import PAST_PAPERS_MATH_G10, EXAM_PAPERS_MATH_G10
from syllabus_g9 import TOPIC_VIDEOS_G9, TOPICS_DATA_G9
from past_papers_g9_math import PAST_PAPERS_MATH_G9, EXAM_PAPERS_MATH_G9
from syllabus_g8 import TOPIC_VIDEOS_G8, TOPICS_DATA_G8
from past_papers_g8_math import PAST_PAPERS_MATH_G8, EXAM_PAPERS_MATH_G8


PAST_PAPERS_G11.update(PAST_PAPERS_MATH_G11)
EXAM_PAPERS_P1.update(EXAM_PAPERS_MATH_G11)

PAST_PAPERS_G10.update(PAST_PAPERS_MATH_G10)
EXAM_PAPERS_G10.update(EXAM_PAPERS_MATH_G10)




PAST_PAPERS_G11.update(PAST_PAPERS_MATH_G11)
EXAM_PAPERS_P1.update(EXAM_PAPERS_MATH_G11)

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
    youtube_url = Column(String, default="")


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
for col_sql in [
    "ALTER TABLE topics ADD COLUMN notes VARCHAR DEFAULT '';",
    "ALTER TABLE topics ADD COLUMN youtube_url VARCHAR DEFAULT '';",
]:
    try:
        with engine.begin() as conn:
            conn.execute(text(col_sql))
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
            # ==================== MATHEMATICS (PAPER 1) ====================
            (11, "Mathematics (Paper 1)", "1. Exponents and Surds",
             "• Laws of Exponents: a^m · a^n = a^(m+n) | a^m / a^n = a^(m-n) | (a^m)^n = a^(mn) | a^(-n) = 1/a^n | a^(m/n) = ⁿ√(a^m).\n• Surds: √(a·b) = √a · √b | √(a/b) = √a / √b (for a, b ≥ 0).\n• Surd Equations: Isolate the radical on one side, square both sides, and ALWAYS check answers in the original equation to reject extraneous roots.",
             [
                 (3, "Simplify completely without a calculator: (27^(2/3)) × (4^(-1/2)).", "numeric", "4.5",
                  ["Rewrite 27 as 3³ and 4 as 2².", "27^(2/3) = (3³)^(2/3) = 3² = 9, and 4^(-1/2) = 1/2."],
                  "27^(2/3) × 4^(-1/2) = (3³)^(2/3) × (2²)^(-1/2) = 3² × 2⁻¹ = 9 × (1/2) = 4,5 (or 9/2)"),
                 (3,
                  "Simplify the surd expression: √50 + √18 - √8 (write in simplest surd form like 6*sqrt(2) or 6√(2)).",
                  "algebraic", "6*sqrt(2)",
                  ["Factor out the largest perfect square inside each root: 50 = 25×2, 18 = 9×2, 8 = 4×2.",
                   "5√2 + 3√2 - 2√2."],
                  "√(25×2) + √(9×2) - √(4×2) = 5√2 + 3√2 - 2√2 = 6√2"),
                 (4, "Solve for x: √(2x + 3) = x (enter only the valid positive solution).", "numeric", "3",
                  ["Square both sides: 2x + 3 = x² -> x² - 2x - 3 = 0.",
                   "Factorise (x - 3)(x + 1) = 0, then check which root satisfies √(2x + 3) = x."],
                  "2x + 3 = x² -> x² - 2x - 3 = 0 -> (x - 3)(x + 1) = 0 -> x = 3 or x = -1.\nCheck x = -1: LHS = √1 = 1 ≠ -1 (invalid). Valid solution: x = 3."),
             ]),
            (11, "Mathematics (Paper 1)", "2. Equations and Inequalities",
             "• Quadratic Formula: x = [-b ± √(b² - 4ac)] / (2a).\n• Nature of Roots (Δ = b² - 4ac): Δ > 0 (real, unequal); Δ = 0 (real, equal); Δ < 0 (non-real / imaginary).\n• Quadratic Inequalities: Get 0 on the RHS, factorise to find critical values, and sketch a parabola or number line to pick the interval.\n• Simultaneous Equations: Isolate x or y in the linear equation and substitute into the quadratic equation.",
             [
                 (3, "Solve for x: x² - 5x - 14 = 0. Enter the POSITIVE root only.", "numeric", "7",
                  ["Factorise into two brackets: (x - 7)(x + 2) = 0.", "Set each factor equal to zero."],
                  "(x - 7)(x + 2) = 0 -> x = 7 or x = -2. Positive root = 7."),
                 (3, "Calculate the discriminant (Δ = b² - 4ac) of 2x² - 3x + 5 = 0.", "numeric", "-31",
                  ["Identify a = 2, b = -3, c = 5.", "Δ = (-3)² - 4(2)(5)."],
                  "Δ = (-3)² - 4(2)(5) = 9 - 40 = -31 (roots are non-real)."),
                 (4, "Determine the value of k for which x² + 6x + k = 0 has EQUAL real roots.", "numeric", "9",
                  ["For equal real roots, set Δ = b² - 4ac = 0.", "6² - 4(1)(k) = 0."],
                  "Δ = 0 -> 6² - 4(1)(k) = 0 -> 36 - 4k = 0 -> k = 9."),
             ]),
            (11, "Mathematics (Paper 1)", "3. Number Patterns",
             "• Linear Pattern: Constant first difference d. General term: Tn = a + (n - 1)d.\n• Quadratic Pattern: Constant second difference (2a). General term: Tn = an² + bn + c.\n• Finding a, b, c: 2a = second difference; 3a + b = T₂ - T₁ (first difference); a + b + c = T₁.",
             [
                 (4, "Consider the quadratic sequence: 3 ; 8 ; 15 ; 24 ; ... Calculate the 10th term (T₁₀).", "numeric",
                  "120",
                  ["First differences: 5, 7, 9. Second difference: 2a = 2 -> a = 1.",
                   "3a + b = 5 -> b = 2; a + b + c = 3 -> c = 0. So Tn = n² + 2n."],
                  "2a = 2 -> a = 1; 3(1) + b = 5 -> b = 2; 1 + 2 + c = 3 -> c = 0.\nTn = n² + 2n -> T₁₀ = 10² + 2(10) = 120."),
                 (3,
                  "In a quadratic number pattern, T₁ = 4, T₂ = 9, and T₃ = 18. Calculate the constant second difference.",
                  "numeric", "4",
                  ["First differences: T₂ - T₁ = 5 and T₃ - T₂ = 9.", "Second difference = 9 - 5."],
                  "First differences: 9 - 4 = 5 and 18 - 9 = 9 -> Second difference = 9 - 5 = 4."),
             ]),
            (11, "Mathematics (Paper 1)", "4. Functions and Graphs",
             "• Parabola: f(x) = a(x - p)² + q (turning point at (p ; q); axis of symmetry x = p).\n• Hyperbola: f(x) = a/(x - p) + q (vertical asymptote x = p; horizontal asymptote y = q).\n• Exponential: f(x) = a·b^(x - p) + q (horizontal asymptote y = q).\n• Trig Graphs: y = a·sin(kx + p) + q (amplitude = |a|; period = 360°/k).",
             [
                 (3, "Determine the y-value of the turning point of f(x) = -2(x - 3)² + 5.", "numeric", "5",
                  ["Compare with vertex form f(x) = a(x - p)² + q.", "Turning point is (p ; q) = (3 ; 5)."],
                  "In f(x) = -2(x - 3)² + 5, the turning point is (3 ; 5), so the y-value is 5."),
                 (3,
                  "Write down the equation of the horizontal asymptote of g(x) = 4/(x + 2) - 7 (enter only the number, e.g. -7).",
                  "numeric", "-7",
                  ["For f(x) = a/(x - p) + q, the horizontal asymptote is y = q.", "Here q = -7."],
                  "Horizontal asymptote is y = -7."),
                 (3, "State the period (in degrees) of the graph y = 3·cos(2x).", "numeric", "180",
                  ["For y = a·cos(kx), Period = 360° / k.", "Divide 360° by 2."],
                  "Period = 360° / 2 = 180°."),
             ]),
            (11, "Mathematics (Paper 1)", "5. Financial Mathematics",
             "• Simple Decay (Straight-Line Depreciation): A = P(1 - i·n).\n• Compound Growth: A = P(1 + i)^n | Compound Decay (Reducing Balance): A = P(1 - i)^n.\n• Nominal vs Effective Interest Rate: 1 + i_eff = (1 + i_nom / m)^m (m = 12 monthly, 4 quarterly, 2 semi-annually).",
             [
                 (4,
                  "A laptop worth R12 000 depreciates at 15% p.a. on a reducing-balance basis for 3 years. Calculate its book value in Rands (round to 2 decimal places).",
                  "numeric", "7369.50",
                  ["Use A = P(1 - i)^n with P = 12 000, i = 0,15, n = 3.", "12 000 × (0,85)³."],
                  "A = 12 000(1 - 0,15)³ = 12 000(0,85)³ = R7 369,50"),
                 (4,
                  "Convert a nominal interest rate of 12% p.a. compounded monthly into an effective annual interest rate (in %, round to 2 decimal places).",
                  "numeric", "12.68",
                  ["Use 1 + i_eff = (1 + 0,12 / 12)^12.", "i_eff = (1,01)^12 - 1, then multiply by 100."],
                  "1 + i_eff = (1 + 0,12/12)^12 = (1,01)^12 = 1,126825 -> i_eff = 12,68%"),
             ]),
            (11, "Mathematics (Paper 1)", "6. Probability",
             "• Addition Rule: P(A or B) = P(A) + P(B) - P(A and B).\n• Mutually Exclusive Events: P(A and B) = 0, so P(A or B) = P(A) + P(B).\n• Independent Events: P(A and B) = P(A) × P(B).\n• Complementary Events: P(not A) = 1 - P(A).",
             [
                 (3, "Events A and B are independent with P(A) = 0,4 and P(B) = 0,5. Calculate P(A or B).", "numeric",
                  "0.7",
                  ["First find P(A and B) = P(A) × P(B) = 0,4 × 0,5 = 0,2.",
                   "Then use P(A or B) = P(A) + P(B) - P(A and B)."],
                  "P(A and B) = 0,4 × 0,5 = 0,20\nP(A or B) = 0,4 + 0,5 - 0,20 = 0,70"),
                 (3, "If P(A) = 0,35, P(B) = 0,45, and A and B are mutually exclusive, calculate P(A or B).", "numeric",
                  "0.8",
                  ["For mutually exclusive events, P(A and B) = 0.", "Add P(A) + P(B)."],
                  "P(A or B) = 0,35 + 0,45 = 0,80"),
             ]),
            # ==================== MATHEMATICS (PAPER 2) ====================
            (11, "Mathematics (Paper 2)", "7. Analytical Geometry",
             "• Distance: d = √[(x₂ - x₁)² + (y₂ - y₁)²].\n• Midpoint: M = ((x₁ + x₂)/2 ; (y₁ + y₂)/2).\n• Gradient: m = (y₂ - y₁) / (x₂ - x₁). Parallel: m₁ = m₂ | Perpendicular: m₁ × m₂ = -1.\n• Angle of Inclination (θ): tan(θ) = m (if m < 0, θ = 180° + tan⁻¹(m)).",
             [
                 (3, "Calculate the distance between points A(-2 ; 1) and B(4 ; 9).", "numeric", "10",
                  ["Use d = √[(x₂ - x₁)² + (y₂ - y₁)²].", "d = √[(4 - (-2))² + (9 - 1)²] = √(6² + 8²)."],
                  "d = √[(4 + 2)² + (9 - 1)²] = √(36 + 64) = √100 = 10 units"),
                 (3,
                  "Line AB has a gradient of m = -1. Calculate its angle of inclination θ (in degrees) with the positive x-axis.",
                  "numeric", "135",
                  ["Use tan(θ) = -1.", "Since m < 0, θ is obtuse: θ = 180° - 45°."],
                  "tan(θ) = -1 -> reference angle = 45° -> θ = 180° - 45° = 135°"),
                 (3,
                  "Line L₁ has gradient 2/3. What is the gradient of a line L₂ perpendicular to L₁? (Enter as decimal -1.5 or fraction -3/2).",
                  "numeric", "-1.5",
                  ["For perpendicular lines, m₁ × m₂ = -1.", "(2/3) × m₂ = -1 -> m₂ = -3/2."],
                  "m₂ = -1 / (2/3) = -3/2 = -1,5"),
             ]),
            (11, "Mathematics (Paper 2)", "8. Trigonometry",
             "• Reduction Formulae (CAST): 180° - θ (Sin +); 180° + θ (Tan +); 360° - θ or -θ (Cos +).\n• Co-functions: sin(90° - θ) = cos(θ) | cos(90° - θ) = sin(θ) | sin(90° + θ) = cos(θ) | cos(90° + θ) = -sin(θ).\n• Identities: tan(θ) = sin(θ)/cos(θ) and sin²(θ) + cos²(θ) = 1.\n• 2D Triangle Rules: Sine Rule a/sinA = b/sinB | Cosine Rule a² = b² + c² - 2bc·cosA | Area = ½ab·sinC.",
             [
                 (3, "Simplify without a calculator: sin(150°) + cos(300°).", "numeric", "1",
                  ["sin(150°) = sin(180° - 30°) = sin(30°) = 0,5.",
                   "cos(300°) = cos(360° - 60°) = cos(60°) = 0,5."],
                  "sin(150°) + cos(300°) = sin(30°) + cos(60°) = 0,5 + 0,5 = 1"),
                 (4, "In ΔABC, AB = 8 cm, AC = 10 cm, and angle A = 30°. Calculate the area of ΔABC in cm².", "numeric",
                  "20",
                  ["Use Area = ½·b·c·sin(A).", "Area = 0,5 × 8 × 10 × sin(30°)."],
                  "Area = ½(8)(10)sin(30°) = 40 × 0,5 = 20 cm²"),
                 (4, "Solve for θ if 2·sin(θ) - 1 = 0 for 0° ≤ θ ≤ 90° (enter angle in degrees).", "numeric", "30",
                  ["Isolate sin(θ): sin(θ) = 1/2 = 0,5.", "θ = sin⁻¹(0,5)."],
                  "2·sin(θ) = 1 -> sin(θ) = 0,5 -> θ = 30°"),
             ]),
            (11, "Mathematics (Paper 2)", "9. Euclidean Geometry & Measurement",
             "• Circle Centre Theorems: Line from centre ⊥ chord bisects chord; Angle at centre = 2 × angle at circumference; Angle in a semi-circle = 90°.\n• Cyclic Quadrilaterals: Opposite angles are supplementary (add up to 180°); Exterior angle = interior opposite angle.\n• Tangents: Tangent ⊥ radius; Two tangents from same external point are equal; Tan-Chord Theorem (angle between tangent and chord = angle in alternate segment).",
             [
                 (3,
                  "O is the centre of a circle. If reflex/obtuse angle AOB at the centre is 114°, calculate angle ACB at the circumference subtended by the same arc AB (in degrees).",
                  "numeric", "57",
                  ["Use theorem: Angle at centre = 2 × angle at circumference.", "Divide 114° by 2."],
                  "∠ACB = 114° / 2 = 57° (∠ at centre = 2 × ∠ at circumference)"),
                 (3,
                  "ABCD is a cyclic quadrilateral. If angle A = 78°, calculate the size of opposite angle C (in degrees).",
                  "numeric", "102",
                  ["Opposite angles of a cyclic quadrilateral are supplementary (sum to 180°).", "180° - 78°."],
                  "∠C = 180° - 78° = 102° (opp. ∠s of cyclic quad)"),
                 (3,
                  "PT is a tangent to a circle at T, and chord TA makes an angle of 64° with tangent PT. Find the angle subtended by chord TA in the alternate segment (in degrees).",
                  "numeric", "64",
                  ["Apply the Tan-Chord Theorem.",
                   "Angle between tangent and chord equals the angle in the alternate segment."],
                  "64° (tan-chord theorem)"),
             ]),
            (11, "Mathematics (Paper 2)", "10. Statistics",
             "• Five-Number Summary: Min, Q1 (lower quartile), Q2 (median), Q3 (upper quartile), Max.\n• Spread: Range = Max - Min | Interquartile Range (IQR) = Q3 - Q1.\n• Skewness: Mean > Median (positively skewed / skewed right); Mean < Median (negatively skewed / skewed left); Mean ≈ Median (symmetrical).\n• Standard Deviation (σ): Measures spread around the mean; ~68% of data lies within 1 standard deviation of the mean (x̄ - σ ; x̄ + σ).",
             [
                 (3,
                  "Given the ordered dataset: 12 ; 15 ; 18 ; 20 ; 24 ; 28 ; 35. Calculate the Interquartile Range (IQR).",
                  "numeric", "13",
                  ["Median Q2 = 20. Lower half: 12, 15, 18 -> Q1 = 15. Upper half: 24, 28, 35 -> Q3 = 28.",
                   "IQR = Q3 - Q1."],
                  "Q1 = 15, Q3 = 28 -> IQR = 28 - 15 = 13"),
                 (3,
                  "A dataset has a mean of 60 and a standard deviation of 8. How many marks is ONE standard deviation below the mean?",
                  "numeric", "52",
                  ["One standard deviation below the mean is x̄ - σ.", "60 - 8."],
                  "x̄ - σ = 60 - 8 = 52"),
             ]),
        ]
        topics_data.extend(TOPICS_DATA_G10)

        topics_data.extend(TOPICS_DATA_G9)
        topics_data.extend(TOPICS_DATA_G8)


        valid_topics_by_grade = {}
        for grade, subj, tname, _, _ in topics_data:
            valid_topics_by_grade.setdefault(grade, set()).add((subj, tname))

        for grade, valid_pairs in valid_topics_by_grade.items():
            existing_topics = db.query(Topic).filter(Topic.grade == grade).all()
            for old_t in existing_topics:
                if (old_t.subject, old_t.name) not in valid_pairs:
                    db.query(Question).filter(Question.topic_id == old_t.id).delete(synchronize_session=False)
                    db.query(StudentMastery).filter(StudentMastery.topic_id == old_t.id).delete(
                        synchronize_session=False)
                    db.delete(old_t)

        for grade, subj, tname, notes, questions in topics_data:
            video_map = {11: TOPIC_VIDEOS, 10: TOPIC_VIDEOS_G10, 9: TOPIC_VIDEOS_G9, 8: TOPIC_VIDEOS_G8}.get(grade, {})
            papers_map = {11: PAST_PAPERS_G11, 10: PAST_PAPERS_G10, 9: PAST_PAPERS_MATH_G9, 8: PAST_PAPERS_MATH_G8}.get(
                grade, {})

            video_url = video_map.get(tname, "")

            topic = db.query(Topic).filter(Topic.grade == grade, Topic.subject == subj, Topic.name == tname).first()
            if not topic:
                topic = Topic(grade=grade, subject=subj, name=tname, notes=notes, youtube_url=video_url)
                db.add(topic)
                db.flush()
            else:
                topic.notes = notes
                topic.youtube_url = video_url

            all_questions = questions + papers_map.get(tname, [])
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


@app.get("/exam-papers/{grade}")
def get_exam_papers_by_grade(grade: int, db: Session = Depends(get_db)):
    source_papers = {
        11: EXAM_PAPERS_P1,
        10: EXAM_PAPERS_G10,
        9: EXAM_PAPERS_MATH_G9,
        8: EXAM_PAPERS_MATH_G8,
    }.get(grade, {})

    structured = {}
    for topic_name, papers in source_papers.items():
        topic = db.query(Topic).filter(Topic.grade == grade, Topic.name == topic_name).first()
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
    return {
        "topics": [
            {"id": t.id, "subject": t.subject, "name": t.name, "youtube_url": t.youtube_url}
            for t in topics
        ]
    }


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
        "topic_youtube_url": chosen_topic.youtube_url,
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
            results.append({
                "student_name": student.name,
                "phone": student.phone,
                "grade": student.grade,
                "subject": topic.subject,
                "topic_name": topic.name,
                "mastery_percent": round(r.mastery_score * 100),
                "attempts": r.attempts,
                "updated_at": r.updated_at.isoformat() if r.updated_at else None,
            })
    return {"progress": results}
