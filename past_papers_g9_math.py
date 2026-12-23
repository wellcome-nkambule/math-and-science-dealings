# past_papers_g9_math.py

EXAM_PAPERS_MATH_G9 = {
    "1. Whole Numbers, Integers & Exponents": [
        {
            "paper_id": "g9_math_num_2023",
            "title": "Grade 9 Paper 1 (Q1 - Integers, Scientific Notation & Exponent Laws [15 Marks])",
            "image_url": "/static/papers/g9_math_num_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q1.1] Calculate without a calculator: (-4)² - ∛(-27) + (-12) ÷ 3.", "numeric", "15",
                 ["(-4)² = 16, ∛(-27) = -3, and (-12) ÷ 3 = -4.", "16 - (-3) + (-4) = 16 + 3 - 4 = 15."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• (-4)² = 16, ∛(-27) = -3, (-12) ÷ 3 = -4 (✓✓)\n• 16 + 3 - 4 = 15 (✓)"),
                (3, "[Q1.2] Simplify: (3x²y³)² / (9x³y⁴) (enter e.g. x*y^2).", "algebraic", "x*y**2",
                 ["Expand numerator: (3x²y³)² = 9x⁴y⁶.", "Divide coefficients and subtract exponents: (9/9)x^(4-3)y^(6-4) = xy²."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• Numerator = 9x⁴y⁶ (✓)\n• = x^(4-3) · y^(6-4) = xy² (✓✓)"),
                (3, "[Q1.3] Calculate: (2 × 10⁴) × (4,5 × 10⁻²) as a standard number.", "numeric", "900",
                 ["Multiply coefficients: 2 × 4,5 = 9; add exponents: 10^(4 + (-2)) = 10².", "9 × 10² = 900."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• (2 × 4,5) × 10^(4 - 2) = 9 × 10² (✓✓)\n• = 900 (✓)"),
            ],
        }
    ],
    "2. Numeric & Geometric Patterns": [
        {
            "paper_id": "g9_math_pat_2023",
            "title": "Grade 9 Paper 1 (Q2 - Linear & Geometric Patterns [10 Marks])",
            "image_url": "/static/papers/g9_math_pat_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q2.1] Determine the general term Tn of the sequence: 7 ; 12 ; 17 ; 22 ; ... (enter e.g. 5n + 2).", "text", "5n + 2",
                 ["First term a = 7 and constant difference d = 5.", "Tn = 7 + (n - 1)(5) = 5n + 2."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• Tn = a + (n - 1)d = 7 + (n - 1)(5) (✓✓)\n• Tn = 5n + 2 (✓)"),
                (3, "[Q2.2] Which term in the sequence 7 ; 12 ; 17 ; 22 ; ... has a value of 152?", "numeric", "31",
                 ["Set 5n + 2 = 152.", "5n = 150 → n = 30."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• 5n + 2 = 152 (✓)\n• 5n = 150 → n = 30 (✓✓)"),
                (2, "[Q2.3] Write down the 5th term of the geometric sequence: 3 ; 6 ; 12 ; 24 ; ...", "numeric", "48",
                 ["Each term is multiplied by constant ratio r = 2.", "24 × 2 = 48."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Constant ratio r = 2 → T₅ = 24 × 2 = 48 (✓✓)"),
            ],
        }
    ],
    "3. Algebraic Expressions": [
        {
            "paper_id": "g9_math_alg_2023",
            "title": "Grade 9 Paper 1 (Q3 - Products, Factorisation & Algebraic Fractions [16 Marks])",
            "image_url": "/static/papers/g9_math_alg_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q3.1] Expand and simplify: (2x - 3)² - (x + 4)(x - 4) (enter e.g. 3x^2 - 12x + 25).", "algebraic", "3*x**2 - 12*x + 25",
                 ["(2x - 3)² = 4x² - 12x + 9 and (x + 4)(x - 4) = x² - 16.", "4x² - 12x + 9 - (x² - 16) = 3x² - 12x + 25."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• (4x² - 12x + 9) - (x² - 16) (✓✓)\n• = 3x² - 12x + 25 (✓)"),
                (3, "[Q3.2] Factorise completely: 3x² - 75 (enter e.g. 3(x-5)(x+5)).", "text", "3(x-5)(x+5)",
                 ["Take out HCF = 3: 3(x² - 25).", "Apply difference of two squares: 3(x - 5)(x + 5)."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• 3(x² - 25) (✓)\n• = 3(x - 5)(x + 5) (✓✓)"),
                (3, "[Q3.3] Simplify: (x² - 9) / (x + 3) (enter e.g. x - 3).", "algebraic", "x - 3",
                 ["Factorise numerator: (x - 3)(x + 3).", "Cancel common factor (x + 3) → x - 3."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• [(x - 3)(x + 3)] / (x + 3) (✓✓)\n• = x - 3 (✓)"),
            ],
        }
    ],
    "4. Algebraic Equations": [
        {
            "paper_id": "g9_math_eq_2023",
            "title": "Grade 9 Paper 1 (Q4 - Linear, Fractional & Quadratic Equations [14 Marks])",
            "image_url": "/static/papers/g9_math_eq_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q4.1] Solve for x: (2x - 1)/3 - (x + 2)/2 = 1.", "numeric", "14",
                 ["Multiply all terms by LCD = 6: 2(2x - 1) - 3(x + 2) = 6.", "4x - 2 - 3x - 6 = 6 → x - 8 = 6 → x = 14."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• Multiply by 6: 2(2x - 1) - 3(x + 2) = 6 (✓)\n• 4x - 2 - 3x - 6 = 6 → x - 8 = 6 (✓)\n• x = 14 (✓)"),
                (3, "[Q4.2] Solve for x: x² - 3x - 10 = 0 (enter both roots separated by a comma, e.g. 5, -2).", "text", "5, -2",
                 ["Factorise: (x - 5)(x + 2) = 0.", "x = 5 or x = -2."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• (x - 5)(x + 2) = 0 (✓✓)\n• x = 5 or x = -2 (✓)"),
                (3, "[Q4.3] Solve for x: 3^(2x - 1) = 27.", "numeric", "2",
                 ["Write 27 = 3³.", "2x - 1 = 3 → 2x = 4 → x = 2."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• 3^(2x - 1) = 3³ (✓)\n• 2x - 1 = 3 → 2x = 4 → x = 2 (✓✓)"),
            ],
        }
    ],
    "5. Functions & Graphs (Linear)": [
        {
            "paper_id": "g9_math_func_2023",
            "title": "Grade 9 Paper 1 (Q5 - Straight Line Graphs & Equations [11 Marks])",
            "image_url": "/static/papers/g9_math_func_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q5.1] Determine the equation of the straight line with gradient m = -2 passing through (3 ; 1) (enter e.g. y = -2x + 7).", "text", "y = -2x + 7",
                 ["Substitute m = -2 and (3 ; 1) into y = mx + c: 1 = -2(3) + c.", "1 = -6 + c → c = 7 → y = -2x + 7."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• y = -2x + c → 1 = -2(3) + c (✓✓)\n• c = 7 → y = -2x + 7 (✓)"),
                (2, "[Q5.2] Write down the gradient of a line parallel to 3y - 6x = 9.", "numeric", "2",
                 ["Rewrite in y = mx + c form: 3y = 6x + 9 → y = 2x + 3.", "Parallel lines have equal gradients: m = 2."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• y = 2x + 3 → m = 2 (✓✓)"),
            ],
        }
    ],
    "6. Geometry of Straight Lines & 2D Shapes": [
        {
            "paper_id": "g9_math_geom_2023",
            "title": "Grade 9 Paper 2 (Q1 & Q2 - Parallel Lines, Triangles & Congruence [16 Marks])",
            "image_url": "/static/papers/g9_math_geom_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q1.1] In isosceles ΔPQR, PQ = PR and vertex angle ∠P = 44°. Calculate the size of base angle ∠Q (in degrees).", "numeric", "68",
                 ["Base angles opposite equal sides are equal: ∠Q = ∠R.", "∠Q = (180° - 44°) / 2 = 136° / 2 = 68°."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• ∠Q = ∠R (angles opposite equal sides PQ = PR) (✓)\n• ∠Q = (180° - 44°) / 2 = 68° (✓✓)"),
                (3, "[Q2.1] Two triangles ΔABC and ΔDEF have AB = DE, BC = EF, and included angle ∠B = ∠E. State the case of congruence (e.g. SAS).", "text", "sas",
                 ["Two pairs of sides and the angle between them are equal.", "SAS (Side-Angle-Side)."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• ΔABC ≡ ΔDEF (SAS) (✓✓✓)"),
            ],
        }
    ],
    "7. Theorem of Pythagoras & Measurement": [
        {
            "paper_id": "g9_math_meas_2023",
            "title": "Grade 9 Paper 2 (Q3 - Pythagoras & Cylinder Volume/Surface Area [12 Marks])",
            "image_url": "/static/papers/g9_math_meas_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q3.1] A ladder of length 10 m leans against a vertical wall with its foot 6 m from the wall. How high up the wall (in m) does the ladder reach?", "numeric", "8",
                 ["Use Pythagoras: h² + 6² = 10².", "h² = 100 - 36 = 64 → h = 8 m."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• h² = 10² - 6² = 100 - 36 = 64 (✓✓)\n• h = 8 m (✓)"),
                (4, "[Q3.2] Calculate the volume (in cm³) of a cylinder with radius r = 7 cm and height h = 10 cm (use π = 3,14; round to 2 decimal places).", "numeric", "1538.6",
                 ["Use V = π · r² · h = 3,14 × 7² × 10.", "3,14 × 49 × 10 = 1 538,6 cm³."],
                 "STEP-BY-STEP MEMO [4 marks]:\n• V = πr²h = 3,14 × 7² × 10 (✓✓)\n• = 1 538,6 cm³ (✓✓)"),
            ],
        }
    ],
    "8. Data Handling & Probability": [
        {
            "paper_id": "g9_math_stat_2023",
            "title": "Grade 9 Paper 2 (Q4 - Measures of Central Tendency & Tree Probability [10 Marks])",
            "image_url": "/static/papers/g9_math_stat_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Q4.1] Determine the median of the test scores: 42 ; 68 ; 55 ; 71 ; 49 ; 60.", "numeric", "57.5",
                 ["First sort in ascending order: 42, 49, 55, 60, 68, 71.", "Average of the two middle values (55 and 60): (55 + 60) / 2 = 57,5."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• Ordered: 42 ; 49 ; 55 ; 60 ; 68 ; 71 (✓)\n• Median = (55 + 60) / 2 = 57,5 (✓✓)"),
                (3, "[Q4.2] A bag contains 3 red, 5 blue, and 2 green marbles. Calculate the probability of drawing a blue marble (enter as a decimal, e.g. 0.5).", "numeric", "0.5",
                 ["Total marbles = 3 + 5 + 2 = 10.", "P(blue) = 5 / 10 = 0,5."],
                 "STEP-BY-STEP MEMO [3 marks]:\n• Total marbles = 10 → P(blue) = 5 / 10 = 0,5 (✓✓✓)"),
            ],
        }
    ],
}

PAST_PAPERS_MATH_G9 = {
    topic_name: [q for paper in papers for q in paper["questions"]]
    for topic_name, papers in EXAM_PAPERS_MATH_G9.items()
}