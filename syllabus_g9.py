# syllabus_g9.py

TOPIC_VIDEOS_G9 = {
    "1. Whole Numbers, Integers & Exponents": "https://youtube.com",
    "2. Numeric & Geometric Patterns": "https://youtube.com",
    "3. Algebraic Expressions": "https://youtube.com",
    "4. Algebraic Equations": "https://youtube.com",
    "5. Functions & Graphs (Linear)": "https://youtube.com",
    "6. Geometry of Straight Lines & 2D Shapes": "https://youtube.com",
    "7. Theorem of Pythagoras & Measurement": "https://youtube.com",
    "8. Data Handling & Probability": "https://youtube.com",
}

TOPICS_DATA_G9 = [
    # ==================== MATHEMATICS (PAPER 1) ====================
    (
        9,
        "Mathematics (Paper 1)",
        "1. Whole Numbers, Integers & Exponents",
        "• Integers: (-) × (-) = (+) | (-) × (+) = (-) | BODMAS order of operations.\n"
        "• Exponent Laws: a^m · a^n = a^(m+n) | a^m / a^n = a^(m-n) | (a^m)^n = a^(mn) | a^0 = 1 | a^(-n) = 1/a^n.\n"
        "• Scientific Notation: a × 10^n where 1 ≤ a < 10.",
        [
            (2, "Calculate: -8 - (-15) + (-4).", "numeric", "3",
             ["Subtracting a negative is adding: -8 + 15 - 4.", "7 - 4 = 3."],
             "-8 + 15 - 4 = 3"),
            (3, "Simplify using exponent laws: (2x³)² · x⁻² (enter e.g. 4x^4).", "algebraic", "4*x**4",
             ["Square both parts inside the bracket: 2² · (x³)² = 4x⁶.", "Multiply 4x⁶ · x⁻² = 4x^(6-2) = 4x⁴."],
             "(2x³)² · x⁻² = 4x⁶ · x⁻² = 4x⁴"),
            (2, "Calculate: 3⁰ + 2⁻² (enter as a decimal, e.g. 1.25).", "numeric", "1.25",
             ["Any non-zero base to the power 0 is 1 (3⁰ = 1), and 2⁻² = 1/2² = 1/4 = 0,25.", "1 + 0,25 = 1,25."],
             "3⁰ + 2⁻² = 1 + 1/4 = 1,25"),
        ],
    ),
    (
        9,
        "Mathematics (Paper 1)",
        "2. Numeric & Geometric Patterns",
        "• Constant Difference (Linear): Tn = a + (n - 1)d where a = T₁ and d = T₂ - T₁.\n"
        "• Constant Ratio (Geometric): Tn = a · r^(n - 1) where r = T₂ / T₁.",
        [
            (2, "Write down the next term in the sequence: 5 ; 9 ; 13 ; 17 ; ...", "numeric", "21",
             ["Find the constant difference: 9 - 5 = 4.", "17 + 4 = 21."],
             "Constant difference d = 4 → Next term = 17 + 4 = 21"),
            (3, "Determine the 15th term (T₁₅) of the pattern Tn = 4n - 3.", "numeric", "57",
             ["Substitute n = 15 into Tn = 4n - 3.", "4(15) - 3 = 60 - 3 = 57."],
             "T₁₅ = 4(15) - 3 = 60 - 3 = 57"),
        ],
    ),
    (
        9,
        "Mathematics (Paper 1)",
        "3. Algebraic Expressions",
        "• FOIL / Products: (a + b)(c + d) = ac + ad + bc + bd | (a + b)(a - b) = a² - b² | (a ± b)² = a² ± 2ab + b².\n"
        "• Factorisation: 1. Highest Common Factor (HCF); 2. Difference of Two Squares (a² - b²); 3. Quadratic Trinomial (x² + bx + c).",
        [
            (3, "Expand and simplify: (x + 5)(x - 3) (enter e.g. x^2 + 2x - 15).", "algebraic", "x**2 + 2*x - 15",
             ["Multiply out: x² - 3x + 5x - 15.", "Combine like terms: x² + 2x - 15."],
             "(x + 5)(x - 3) = x² - 3x + 5x - 15 = x² + 2x - 15"),
            (3, "Factorise fully: x² - 9x + 20 (enter e.g. (x-4)(x-5)).", "text", "(x-4)(x-5)",
             ["Find two numbers that multiply to +20 and add to -9.", "-4 and -5 → (x - 4)(x - 5)."],
             "x² - 9x + 20 = (x - 4)(x - 5)"),
        ],
    ),
    (
        9,
        "Mathematics (Paper 1)",
        "4. Algebraic Equations",
        "• Linear Equations: Collect variable terms on one side and constants on the other.\n"
        "• Quadratic Equations (Zero Product Rule): Factorise into A × B = 0, then A = 0 or B = 0.\n"
        "• Exponential Equations: Write both sides with the same prime base and equate exponents.",
        [
            (3, "Solve for x: 3(2x - 4) = 18.", "numeric", "5",
             ["Divide both sides by 3 (or expand): 2x - 4 = 6.", "2x = 10 → x = 5."],
             "3(2x - 4) = 18 → 2x - 4 = 6 → 2x = 10 → x = 5"),
            (3, "Solve for x: 2^(x + 1) = 32.", "numeric", "4",
             ["Write 32 as a power of 2: 32 = 2⁵.", "x + 1 = 5 → x = 4."],
             "2^(x + 1) = 2⁵ → x + 1 = 5 → x = 4"),
        ],
    ),
    (
        9,
        "Mathematics (Paper 1)",
        "5. Functions & Graphs (Linear)",
        "• Straight Line Equation: y = m·x + c.\n"
        "• Gradient: m = (y₂ - y₁) / (x₂ - x₁) = rise / run.\n"
        "• Intercepts: For x-intercept set y = 0; for y-intercept set x = 0 (gives (0 ; c)).",
        [
            (3, "Determine the gradient of the straight line passing through A(1 ; 2) and B(4 ; 11).", "numeric", "3",
             ["Use m = (y₂ - y₁) / (x₂ - x₁).", "(11 - 2) / (4 - 1) = 9 / 3 = 3."],
             "m = (11 - 2) / (4 - 1) = 9 / 3 = 3"),
            (2, "Determine the x-intercept of the line y = 2x - 8 (enter just the x-value, e.g. 4).", "numeric", "4",
             ["Set y = 0: 0 = 2x - 8.", "2x = 8 → x = 4."],
             "0 = 2x - 8 → 2x = 8 → x = 4"),
        ],
    ),
    # ==================== MATHEMATICS (PAPER 2) ====================
    (
        9,
        "Mathematics (Paper 2)",
        "6. Geometry of Straight Lines & 2D Shapes",
        "• Straight Line Angles: Adjacent angles on a straight line = 180° | Vertically opposite angles are equal.\n"
        "• Parallel Lines (FUN): Corresponding angles equal (F); Alternate angles equal (Z); Co-interior angles sum to 180° (U).\n"
        "• Triangles: Interior angles sum to 180° | Exterior angle = sum of two interior opposite angles.",
        [
            (3, "Two co-interior angles between parallel lines are (2x + 10)° and 70°. Calculate the value of x (in degrees).", "numeric", "50",
             ["Co-interior angles between parallel lines add up to 180°.", "(2x + 10) + 70 = 180 → 2x + 80 = 180 → 2x = 100."],
             "2x + 10 + 70 = 180° → 2x = 100° → x = 50°"),
            (3, "In ΔABC, ∠A = 48° and ∠B = 67°. Calculate the size of the exterior angle at C (in degrees).", "numeric", "115",
             ["Exterior angle of a triangle = sum of the two interior opposite angles.", "48° + 67° = 115°."],
             "Exterior ∠ at C = ∠A + ∠B = 48° + 67° = 115°"),
        ],
    ),
    (
        9,
        "Mathematics (Paper 2)",
        "7. Theorem of Pythagoras & Measurement",
        "• Pythagoras: In a right-angled triangle, c² = a² + b² (where c is the hypotenuse).\n"
        "• Circle: Circumference C = 2πr | Area A = πr².\n"
        "• Prisms & Cylinders: Volume = Area of base × height | Cylinder V = πr²h, SA = 2πr² + 2πrh.",
        [
            (3, "A right-angled triangle has perpendicular sides of 5 cm and 12 cm. Calculate the length of the hypotenuse (in cm).", "numeric", "13",
             ["Use c² = a² + b² = 5² + 12².", "c² = 25 + 144 = 169 → c = √169 = 13 cm."],
             "c² = 5² + 12² = 25 + 144 = 169 → c = 13 cm"),
            (3, "Calculate the volume (in cm³) of a rectangular prism with length 6 cm, width 4 cm, and height 5 cm.", "numeric", "120",
             ["V = length × width × height.", "6 × 4 × 5 = 120 cm³."],
             "V = 6 × 4 × 5 = 120 cm³"),
        ],
    ),
    (
        9,
        "Mathematics (Paper 2)",
        "8. Data Handling & Probability",
        "• Mean = Sum of values / Number of values | Median = Middle ordered value | Mode = Most frequent value | Range = Max - Min.\n"
        "• Probability: P(E) = n(E) / n(S) (always between 0 and 1).",
        [
            (3, "Calculate the mean of the dataset: 12 ; 15 ; 18 ; 21 ; 24.", "numeric", "18",
             ["Add all 5 numbers: 12 + 15 + 18 + 21 + 24 = 90.", "Divide by 5: 90 / 5 = 18."],
             "Mean = (12 + 15 + 18 + 21 + 24) / 5 = 90 / 5 = 18"),
            (2, "A fair 6-sided die is rolled once. What is the probability of rolling a number greater than 4? (Enter as a fraction, e.g. 1/3).", "text", "1/3",
             ["Numbers greater than 4 on a die are {5, 6} → 2 outcomes out of 6.", "2/6 simplifies to 1/3."],
             "P(> 4) = 2/6 = 1/3"),
        ],
    ),
]
