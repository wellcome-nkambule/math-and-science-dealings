TOPIC_VIDEOS_G8 = {
    "1. Whole Numbers & Integers": "https://youtube.com",
    "2. Common & Decimal Fractions": "https://youtube.com",
    "3. Exponents": "https://youtube.com",
    "4. Numeric & Geometric Patterns": "https://youtube.com",
    "5. Algebraic Expressions & Equations": "https://youtube.com",
    "6. Geometry of Straight Lines & 2D Shapes": "https://youtube.com",
    "7. Theorem of Pythagoras & Perimeter/Area": "https://youtube.com",
    "8. Data Handling & Probability": "https://youtube.com",
}

TOPICS_DATA_G8 = [
    # ==================== MATHEMATICS (PAPER 1) ====================
    (
        8,
        "Mathematics (Paper 1)",
        "1. Whole Numbers & Integers",
        "• BODMAS: Brackets, Orders (powers/roots), Division & Multiplication (left to right), Addition & Subtraction.\n"
        "• HCF & LCM: Use prime factorisation to find Highest Common Factor and Lowest Common Multiple.\n"
        "• Integers: (+)(-) = (-) | (-)(-) = (+).",
        [
            (2, "Calculate: 24 ÷ 6 + 3 × (8 - 5).", "numeric", "13",
             ["Brackets first: 8 - 5 = 3.", "Divide & multiply: 4 + 9 = 13."],
             "24 ÷ 6 + 3 × 3 = 4 + 9 = 13"),
            (2, "Calculate: -14 + 9 - (-6).", "numeric", "1",
             ["Subtracting -6 is adding +6: -14 + 9 + 6.", "-5 + 6 = 1."],
             "-14 + 9 + 6 = 1"),
        ],
    ),
    (
        8,
        "Mathematics (Paper 1)",
        "2. Common & Decimal Fractions",
        "• Adding/Subtracting Fractions: Find the Lowest Common Denominator (LCD).\n"
        "• Multiplying Fractions: Numerator × Numerator, Denominator × Denominator.\n"
        "• Dividing Fractions: Keep, Change, Flip (multiply by reciprocal).",
        [
            (3, "Calculate: 2/3 + 3/4 (enter as an improper fraction e.g. 17/12).", "text", "17/12",
             ["LCD of 3 and 4 is 12: 8/12 + 9/12.", "8 + 9 = 17 → 17/12."],
             "8/12 + 9/12 = 17/12"),
            (2, "Calculate 15% of R240.", "numeric", "36",
             ["15% = 15 / 100 = 0,15.", "0,15 × 240 = 36."],
             "(15 / 100) × 240 = R36"),
        ],
    ),
    (
        8,
        "Mathematics (Paper 1)",
        "3. Exponents",
        "• Laws: a^m × a^n = a^(m+n) | a^m ÷ a^n = a^(m-n) | (a^m)^n = a^(mn) | a^0 = 1.\n"
        "• Squares & Cubes: √64 = 8 (since 8² = 64) | ∛27 = 3 (since 3³ = 27).",
        [
            (2, "Calculate: 5² + √36 - ∛8.", "numeric", "29",
             ["5² = 25, √36 = 6, ∛8 = 2.", "25 + 6 - 2 = 29."],
             "25 + 6 - 2 = 29"),
            (2, "Simplify: x⁵ × x³ ÷ x² (enter e.g. x^6).", "algebraic", "x**6",
             ["Add exponents when multiplying, subtract when dividing: 5 + 3 - 2.", "x⁶."],
             "x^(5 + 3 - 2) = x⁶"),
        ],
    ),
    (
        8,
        "Mathematics (Paper 1)",
        "4. Numeric & Geometric Patterns",
        "• Rule: Find the constant difference d between terms: Tn = a + (n - 1)d.",
        [
            (2, "Find the next number in the pattern: 4 ; 11 ; 18 ; 25 ; ...", "numeric", "32",
             ["Constant difference is +7.", "25 + 7 = 32."],
             "25 + 7 = 32"),
            (3, "Use the rule y = 3x + 2 to find y when x = 9.", "numeric", "29",
             ["Substitute x = 9: y = 3(9) + 2.", "27 + 2 = 29."],
             "y = 3(9) + 2 = 29"),
        ],
    ),
    (
        8,
        "Mathematics (Paper 1)",
        "5. Algebraic Expressions & Equations",
        "• Like Terms: Only add/subtract terms with identical variables and exponents.\n"
        "• Distributive Law: a(b + c) = ab + ac.",
        [
            (3, "Simplify: 4(2x - 3) + 5x (enter e.g. 13x - 12).", "algebraic", "13*x - 12",
             ["Multiply out bracket: 8x - 12 + 5x.", "Combine like terms: 13x - 12."],
             "8x - 12 + 5x = 13x - 12"),
            (3, "Solve for x: 4x - 7 = 21.", "numeric", "7",
             ["Add 7 to both sides: 4x = 28.", "Divide by 4: x = 7."],
             "4x = 28 → x = 7"),
        ],
    ),
    # ==================== MATHEMATICS (PAPER 2) ====================
    (
        8,
        "Mathematics (Paper 2)",
        "6. Geometry of Straight Lines & 2D Shapes",
        "• Complementary angles add up to 90° | Supplementary angles add up to 180°.\n"
        "• Angles around a point = 360° | Sum of angles in a triangle = 180° | Quadrilateral = 360°.",
        [
            (2, "Two angles are supplementary. If one angle is 118°, calculate the other angle (in degrees).", "numeric", "62",
             ["Supplementary angles add up to 180°.", "180° - 118° = 62°."],
             "180° - 118° = 62°"),
            (3, "In ΔABC, ∠A = 55° and ∠B = 75°. Calculate ∠C (in degrees).", "numeric", "50",
             ["Interior angles of a triangle add up to 180°.", "180° - (55° + 75°) = 50°."],
             "∠C = 180° - 130° = 50°"),
        ],
    ),
    (
        8,
        "Mathematics (Paper 2)",
        "7. Theorem of Pythagoras & Perimeter/Area",
        "• Pythagoras: Hypotenuse² = side₁² + side₂².\n"
        "• Rectangle: Perimeter = 2(l + b), Area = l × b | Triangle: Area = ½ × base × height.",
        [
            (3, "In a right-angled triangle, the two shorter sides are 3 cm and 4 cm. Calculate the hypotenuse (in cm).", "numeric", "5",
             ["c² = 3² + 4² = 9 + 16 = 25.", "c = √25 = 5 cm."],
             "c = √(9 + 16) = √25 = 5 cm"),
            (2, "Calculate the area (in cm²) of a triangle with base 10 cm and perpendicular height 7 cm.", "numeric", "35",
             ["Area = ½ × base × height.", "0,5 × 10 × 7 = 35 cm²."],
             "Area = ½ × 10 × 7 = 35 cm²"),
        ],
    ),
    (
        8,
        "Mathematics (Paper 2)",
        "8. Data Handling & Probability",
        "• Mean = Sum ÷ Count | Median = Middle ordered number | Mode = Most frequent | Range = Max - Min.\n"
        "• Probability = Favourable outcomes ÷ Total possible outcomes.",
        [
            (2, "Find the range of the numbers: 14 ; 29 ; 8 ; 35 ; 21.", "numeric", "27",
             ["Range = Highest - Lowest.", "35 - 8 = 27."],
             "Range = 35 - 8 = 27"),
            (2, "A coin is tossed once. What is the probability of getting Heads? (Enter as a decimal, e.g. 0.5).", "numeric", "0.5",
             ["1 favourable outcome (Heads) out of 2 possible outcomes (Heads, Tails).", "1 / 2 = 0,5."],
             "P(Heads) = 1/2 = 0,5"),
        ],
    ),
]