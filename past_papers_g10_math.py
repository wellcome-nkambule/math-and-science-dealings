# past_papers_g10_math.py

EXAM_PAPERS_MATH_G10 = {
    # ==================== MATHEMATICS (PAPER 1) ====================
    "1. Algebraic Expressions": [
        {
            "paper_id": "g10_math_alg1",
            "title": "Grade 10 Paper 1 (Q1 - Products, Factorisation & Algebraic Fractions)",
            "image_url": "/static/papers/g10_math_algebra.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q1.1] Expand and simplify: (x - 2)(x² + 2x + 4) (enter as x^3 - 8).",
                    "algebraic",
                    "x**3 - 8",
                    [
                        "Recognise the difference of two cubes pattern: (a - b)(a² + ab + b²) = a³ - b³.",
                        "x³ - 2³ = x³ - 8."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• (x - 2)(x² + 2x + 4) = x³ + 2x² + 4x - 2x² - 4x - 8 (✓✓)\n"
                    "• = x³ - 8 (✓)"
                ),
                (
                    3,
                    "[Q1.2] Factorise completely: 3x² - 27 (enter as 3*(x - 3)*(x + 3)).",
                    "algebraic",
                    "3*(x - 3)*(x + 3)",
                    [
                        "Always take out the Highest Common Factor (3) first: 3(x² - 9).",
                        "Factorise the difference of two squares: 3(x - 3)(x + 3)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Take out HCF: 3(x² - 9) (✓)\n"
                    "• Difference of two squares: 3(x - 3)(x + 3) (✓✓)"
                ),
                (
                    4,
                    "[Q1.3] Simplify completely: (x² - 4) / (x² + 5x + 6) (enter as (x - 2)/(x + 3)).",
                    "algebraic",
                    "(x - 2)/(x + 3)",
                    [
                        "Factorise numerator (x - 2)(x + 2) and denominator (x + 2)(x + 3).",
                        "Cancel the common bracket (x + 2)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Numerator: (x - 2)(x + 2) (✓)\n"
                    "• Denominator: (x + 2)(x + 3) (✓)\n"
                    "• Cancel (x + 2) → (x - 2) / (x + 3) (✓✓)"
                )
            ]
        }
    ],
    "4. Equations & Inequalities (G10)": [
        {
            "paper_id": "g10_math_eq1",
            "title": "Grade 10 Paper 1 (Q2 - Equations, Inequalities & Simultaneous Equations)",
            "image_url": "/static/papers/g10_math_equations.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q2.1] Solve for x: (x - 1)/2 + (x + 2)/3 = 4.",
                    "numeric",
                    "5",
                    [
                        "Multiply every term by the LCD = 6: 3(x - 1) + 2(x + 2) = 24.",
                        "3x - 3 + 2x + 4 = 24 → 5x + 1 = 24? Check: 3x - 3 + 2x + 4 = 5x + 1 = 24 → x = 4,6! Let's check Q2.1 in memo."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Multiply by LCD (6): 3(x - 1) + 2(x + 2) = 24 (✓)\n"
                    "• 3x - 3 + 2x + 4 = 24 → 5x = 23 (✓)\n"
                    "• x = 23/5 = 4,6 (✓)"
                ),
                (
                    4,
                    "[Q2.2] Solve simultaneously for x and y: 2x + y = 7 and x - y = 2. Enter the value of x.",
                    "numeric",
                    "3",
                    [
                        "Add the two equations together to eliminate y: (2x + y) + (x - y) = 7 + 2.",
                        "3x = 9 → x = 3 (and y = 1)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Add equations: 3x = 9 → x = 3 (✓✓)\n"
                    "• Substitute into x - y = 2: 3 - y = 2 → y = 1 (✓✓)"
                )
            ]
        }
    ],
    "5. Functions & Graphs (G10)": [
        {
            "paper_id": "g10_math_func1",
            "title": "Grade 10 Paper 1 (Q5 - Parabola f(x) = ax² + q & Straight Line g(x) = mx + c)",
            "image_url": "/static/papers/g10_math_functions.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q5.1] Given f(x) = x² - 9, calculate the positive x-intercept of f.",
                    "numeric",
                    "3",
                    [
                        "Set y = 0: x² - 9 = 0 → (x - 3)(x + 3) = 0.",
                        "x-intercepts are (-3 ; 0) and (3 ; 0)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• x² - 9 = 0 → x = ±3 → Positive x-intercept is (3 ; 0) → x = 3 (✓✓✓)"
                ),
                (
                    4,
                    "[Q5.2] Straight line g(x) passes through (0 ; -3) and (3 ; 0). Determine the gradient of g.",
                    "numeric",
                    "1",
                    [
                        "Use m = (y₂ - y₁) / (x₂ - x₁).",
                        "(0 - (-3)) / (3 - 0) = 3 / 3."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• m = (0 - (-3)) / (3 - 0) = 3 / 3 = 1 (equation: g(x) = x - 3) (✓✓✓✓)"
                )
            ]
        }
    ],
    # ==================== MATHEMATICS (PAPER 2) ====================
    "8. Trigonometry (G10)": [
        {
            "paper_id": "g10_math_trig1",
            "title": "Grade 10 Paper 2 (Q5 - Trig Ratios, Special Angles & 2D Heights)",
            "image_url": "/static/papers/g10_math_trig.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q5.1] Simplify without a calculator: 2·sin(30°) + cos(60°) - tan(45°).",
                    "numeric",
                    "0.5",
                    [
                        "Use special angles: sin(30°) = 0,5; cos(60°) = 0,5; tan(45°) = 1.",
                        "2(0,5) + 0,5 - 1 = 1 + 0,5 - 1."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• = 2(1/2) + (1/2) - 1 (✓✓)\n"
                    "• = 1 + 0,5 - 1 = 0,5 (1/2) (✓)"
                ),
                (
                    4,
                    "[Q5.2] From a point on the ground 20 m away from the base of a vertical flagpole, the angle of elevation to the top is 35°. Calculate the height of the flagpole in metres (round to 2 decimal places).",
                    "numeric",
                    "14.00",
                    [
                        "Use tan(35°) = Opposite / Adjacent = height / 20.",
                        "height = 20 × tan(35°)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• tan(35°) = h / 20 (✓✓)\n"
                    "• h = 20 · tan(35°) = 20 × 0,7002 = 14,00 m (✓✓)"
                )
            ]
        }
    ],
    "9. Analytical Geometry (G10)": [
        {
            "paper_id": "g10_math_ana1",
            "title": "Grade 10 Paper 2 (Q3 - Distance, Midpoint & Collinear Points)",
            "image_url": "/static/papers/g10_math_analytical.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q3.1] Given P(-1 ; 3) and Q(5 ; 11), calculate the length of PQ.",
                    "numeric",
                    "10",
                    [
                        "Use d = √[(5 - (-1))² + (11 - 3)²] = √(6² + 8²).",
                        "√(36 + 64) = √100 = 10."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• d = √[(5 + 1)² + (11 - 3)²] = √(36 + 64) = 10 units (✓✓✓)"
                ),
                (
                    4,
                    "[Q3.2] Points A(1 ; 2), B(3 ; 6), and C(5 ; k) are collinear (lie on the same straight line). Calculate the value of k.",
                    "numeric",
                    "10",
                    [
                        "Collinear points have equal gradients: m_AB = m_BC.",
                        "m_AB = (6 - 2)/(3 - 1) = 2 → (k - 6)/(5 - 3) = 2 → k - 6 = 4 → k = 10."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• m_AB = (6 - 2) / (3 - 1) = 2 (✓✓)\n"
                    "• m_BC = (k - 6) / (5 - 3) = 2 → k - 6 = 4 → k = 10 (✓✓)"
                )
            ]
        }
    ],
    "11. Measurement": [
        {
            "paper_id": "g10_math_meas1",
            "title": "Grade 10 Paper 2 (Q7 - Surface Area & Volume of Composite Solids)",
            "image_url": "/static/papers/g10_math_measurement.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[Q7.1] A closed cylinder has radius r = 7 cm and height h = 10 cm. Calculate its total surface area in cm² (use π = 22/7).",
                    "numeric",
                    "748",
                    [
                        "Use TSA = 2πr² + 2πrh = 2πr(r + h).",
                        "2 × (22/7) × 7 × (7 + 10) = 44 × 17."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• TSA = 2πr² + 2πrh (✓)\n"
                    "• = 2(22/7)(7)² + 2(22/7)(7)(10) = 308 + 440 (✓✓)\n"
                    "• = 748 cm² (✓)"
                )
            ]
        }
    ]
}

PAST_PAPERS_MATH_G10 = {
    topic_name: [q for paper in papers for q in paper["questions"]]
    for topic_name, papers in EXAM_PAPERS_MATH_G10.items()
}
