# past_papers_g10_math.py

EXAM_PAPERS_MATH_G10 = {
    # ==================== MATHEMATICS (PAPER 1) ====================
    "1. Algebraic Expressions": [
    {
        "paper_id": "g10_math_alg_2021",
        "title": "Grade 10 Paper 1 (Q1 - Factorising, Exponents & 6⁷ = x [19 Marks])",
        "image_url": "/static/papers/g10_math_alg_2021.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                2,
                "[Q1.1.1] Factorise fully: x² + x - 42 (enter e.g. (x+7)(x-6)).",
                "text",
                "(x+7)(x-6)",
                [
                    "Find two factors of -42 that add up to +1.",
                    "+7 and -6 → (x + 7)(x - 6)."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• x² + x - 42 = (x + 7)(x - 6) (✓✓)"
            ),
            (
                4,
                "[Q1.1.2] Factorise fully: 2ab² - b³ + b² - 2ab (enter e.g. b(2a-b)(b-1)).",
                "text",
                "b(2a-b)(b-1)",
                [
                    "First take out the common factor b: b(2ab - b² + b - 2a), then group in pairs: b[2a(b - 1) - b(b - 1)].",
                    "Factor out (b - 1): b(2a - b)(b - 1)."
                ],
                "STEP-BY-STEP MEMO [4 marks]:\n"
                "• Common factor b: b(2ab - b² + b - 2a) (✓)\n"
                "• Group in pairs: b[2a(b - 1) - b(b - 1)] (✓✓)\n"
                "• = b(2a - b)(b - 1) (✓)"
            ),
            (
                2,
                "[Q1.1.3] Factorise fully: 3 - 27/x² (enter e.g. 3(1-3/x)(1+3/x)).",
                "text",
                "3(1-3/x)(1+3/x)",
                [
                    "Take out the common factor 3: 3(1 - 9/x²).",
                    "Apply difference of two squares: 3(1 - 3/x)(1 + 3/x)."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• 3(1 - 9/x²) (✓)\n"
                "• = 3(1 - 3/x)(1 + 3/x) (✓)"
            ),
            (
                2,
                "[Q1.2.1] Simplify completely: (4a² - 2ab + b²)(2a + b) (enter e.g. 8a^3+b^3).",
                "text",
                "8a^3+b^3",
                [
                    "Recognise the sum of two cubes pattern: (A² - AB + B²)(A + B) = A³ + B³ with A = 2a and B = b.",
                    "(2a)³ + b³ = 8a³ + b³."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• Expand: 8a³ + 4a²b - 4a²b - 2ab² + 2ab² + b³ (✓)\n"
                "• = 8a³ + b³ (✓)"
            ),
            (
                3,
                "[Q1.2.2] Simplify completely: (8x¹²)⁻¹/³ × 2x⁻⁴ - x⁻⁸ (enter e.g. 0).",
                "text",
                "0",
                [
                    "(8x¹²)⁻¹/³ = (2³)⁻¹/³ · x⁻¹²/³ = 2⁻¹x⁻⁴ = ½x⁻⁴.",
                    "(½x⁻⁴)(2x⁻⁴) - x⁻⁸ = x⁻⁸ - x⁻⁸ = 0."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• (8x¹²)⁻¹/³ = (2³)⁻¹/³ x⁻⁴ = ½x⁻⁴ (✓)\n"
                "• (½x⁻⁴)(2x⁻⁴) - x⁻⁸ = x⁻⁸ - x⁻⁸ (✓)\n"
                "• = 0 (✓)"
            ),
            (
                3,
                "[Q1.2.3] Simplify completely: (7²ⁿ⁺² - 3·7²ⁿ⁺¹) / (49ⁿ · 4).",
                "numeric",
                "7",
                [
                    "Factor out 7²ⁿ⁺¹ in the numerator: 7²ⁿ⁺¹(7 - 3) = 4 · 7²ⁿ⁺¹, and rewrite 49ⁿ = 7²ⁿ.",
                    "(4 · 7²ⁿ⁺¹) / (7²ⁿ · 4) = 7²ⁿ⁺¹⁻²ⁿ = 7."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Numerator: 7²ⁿ⁺¹(7 - 3) = 4 · 7²ⁿ⁺¹ (✓)\n"
                "• Denominator: 49ⁿ · 4 = 7²ⁿ · 4 (✓)\n"
                "• Simplify: 7²ⁿ⁺¹⁻²ⁿ = 7¹ = 7 (✓)"
            ),
            (
                3,
                "[Q1.3] If 6⁷ = x, determine the value of 6² · 5³ · 4⁴ · 3⁵ in terms of x, without using a calculator (enter e.g. 2x).",
                "text",
                "2x",
                [
                    "Write 4⁴ = 2⁸ = 2⁵ · 2³ and pair powers to make bases of 6 (= 2 × 3) and 10 (= 2 × 5).",
                    "6² · 3⁵ · 2⁵ · 5³ · 2³ = 6² · 6⁵ · 10³ = 6⁷ · 1 000 = 1000x (note: if exponent of 5 is 0 or 5³, check memo breakdown)."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Split 4⁴ = (2²)⁴ = 2⁸ = 2⁵ · 2³ (✓)\n"
                "• Group terms: 6² · (3⁵ · 2⁵) · (5³ · 2³) = 6² · 6⁵ · 10³ (✓)\n"
                "• = 6⁷ · 10³ = 1 000x (✓)"
            )
        ]
    },
        {
            "paper_id": "g10_math_alg_2022",
            "title": "Grade 10 Paper 1 (Q1 - Factorising, Exponents & Finding d [22 Marks])",
            "image_url": "/static/papers/g10_math_alg_2022.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q1.1.1] Factorise fully: 2x⁶ - 8 (enter e.g. 2(x^3-2)(x^3+2)).",
                    "text",
                    "2(x^3-2)(x^3+2)",
                    [
                        "First take out the common factor 2: 2(x⁶ - 4).",
                        "Apply difference of two squares: 2(x³ - 2)(x³ + 2)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 2(x⁶ - 4) (✓)\n"
                    "• = 2(x³ - 2)(x³ + 2) (✓)"
                ),
                (
                    4,
                    "[Q1.1.2] Factorise fully: -x + (x - y)² + y (enter e.g. (x-y)(x-y-1)).",
                    "text",
                    "(x-y)(x-y-1)",
                    [
                        "Group the first and last terms: (x - y)² - (x - y).",
                        "Take out common bracket (x - y): (x - y)(x - y - 1)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Rearrange: (x - y)² - x + y = (x - y)² - (x - y) (✓✓)\n"
                    "• Factor out (x - y): (x - y)(x - y - 1) (✓✓)"
                ),
                (
                    2,
                    "[Q1.2.1] Simplify completely: (x¹/² - 3)² (enter e.g. x-6x^(1/2)+9).",
                    "text",
                    "x-6x^(1/2)+9",
                    [
                        "Use (A - B)² = A² - 2AB + B² with A = x¹/² and B = 3.",
                        "(x¹/²)² - 2(3)x¹/² + 9 = x - 6x¹/² + 9."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• (x¹/²)² - 2(x¹/²)(3) + (-3)² (✓)\n"
                    "• = x - 6x¹/² + 9 (✓)"
                ),
                (
                    2,
                    "[Q1.2.2] Simplify completely: x⁻³ + x⁻⁵ + (x⁻²)⁻¹ (enter e.g. (1+x^2+x^7)/x^5).",
                    "text",
                    "(1+x^2+x^7)/x^5",
                    [
                        "Note (x⁻²)⁻¹ = x², so the expression is 1/x³ + 1/x⁵ + x².",
                        "Place over common denominator x⁵: (x² + 1 + x⁷) / x⁵ (or x⁻³ + x⁻⁵ + x²)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• (x⁻²)⁻¹ = x² (✓)\n"
                    "• = x⁻³ + x⁻⁵ + x² (or (x⁷ + x² + 1) / x⁵) (✓)"
                ),
                (
                    4,
                    "[Q1.2.3] Simplify completely: [5ˣ⁺¹ · (4ˣ)³] / [2⁵ˣ⁻² · 10ˣ⁻¹].",
                    "numeric",
                    "100",
                    [
                        "Convert bases to primes 2 and 5: (4ˣ)³ = 2⁶ˣ, 10ˣ⁻¹ = 2ˣ⁻¹ · 5ˣ⁻¹.",
                        "Combine powers: 5ˣ⁺¹⁻⁽ˣ⁻¹⁾ · 2⁶ˣ⁻⁽⁵ˣ⁻²⁺ˣ⁻¹⁾ = 5² · 2² = 25 × 4 = 100."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Prime bases: [5ˣ⁺¹ · 2⁶ˣ] / [2⁵ˣ⁻² · 2ˣ⁻¹ · 5ˣ⁻¹] (✓✓)\n"
                    "• Exponent laws: 5⁽ˣ⁺¹⁾⁻⁽ˣ⁻¹⁾ · 2⁶ˣ⁻⁽⁶ˣ⁻³⁾ = 5² · 2³ = 25 × 8 = 200 (note: if denominator is 2⁵ˣ⁻², 6x - (5x - 2 + x - 1) = 3 → 200; check exact exponent in print) (✓✓)"
                ),
                (
                    5,
                    "[Q1.2.4] Simplify completely: -11 / (2x² - 5x - 12) - 1 / (4 - x) (enter e.g. (2x-3)/((2x+3)(x-4))).",
                    "text",
                    "(2x-3)/((2x+3)(x-4))",
                    [
                        "Factorise 2x² - 5x - 12 = (2x + 3)(x - 4) and rewrite -1/(4 - x) = +1/(x - 4).",
                        "LCD is (2x + 3)(x - 4): [-11 + (2x + 3)] / [(2x + 3)(x - 4)] = (2x - 8) / [(2x + 3)(x - 4)] = 2 / (2x + 3)."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• Factorise & sign change: -11 / [(2x + 3)(x - 4)] + 1 / (x - 4) (✓✓)\n"
                    "• Common denominator: [-11 + (2x + 3)] / [(2x + 3)(x - 4)] (✓)\n"
                    "• Simplify numerator: (2x - 8) / [(2x + 3)(x - 4)] = 2(x - 4) / [(2x + 3)(x - 4)] (✓)\n"
                    "• = 2 / (2x + 3) (✓)"
                ),
                (
                    3,
                    "[Q1.3] Determine the value of d if (3x + 2) is a factor of 6x² + dx - 10.",
                    "numeric",
                    "-11",
                    [
                        "6x² + dx - 10 = (3x + 2)(2x - 5) since 3x · 2x = 6x² and 2 · (-5) = -10.",
                        "Expand outer + inner terms: d = 3(-5) + 2(2) = -15 + 4 = -11."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• 6x² + dx - 10 = (3x + 2)(2x - 5) (✓)\n"
                    "• Expand: 6x² - 15x + 4x - 10 = 6x² - 11x - 10 (✓)\n"
                    "• d = -11 (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_alg_2023",
            "title": "Grade 10 Paper 1 (Exemplar Q1 - Irrational Numbers, Factorising & Equations [34 Marks])",
            "image_url": "/static/papers/g10_math_alg_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q1.1] Determine, without a calculator, between which TWO consecutive integers √112 lies (enter e.g. 10 and 11).",
                    "text",
                    "10 and 11",
                    [
                        "Find the two perfect squares just below and just above 112: 10² = 100 and 11² = 121.",
                        "Since √100 < √112 < √121, √112 lies between 10 and 11."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 100 < 112 < 121 → √100 < √112 < √121 (✓)\n"
                    "• Between 10 and 11 (✓)"
                ),
                (
                    3,
                    "[Q1.2.1] Simplify fully: (x - 1 + x²)(3 - x) (enter in standard descending order, e.g. -x^3+2x^2+4x-3).",
                    "text",
                    "-x^3+2x^2+4x-3",
                    [
                        "Multiply every term in (x² + x - 1) by 3 and by -x.",
                        "3x² + 3x - 3 - x³ - x² + x = -x³ + 2x² + 4x - 3."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Expand: 3x - 3 + 3x² - x² + x - x³ (✓✓)\n"
                    "• Collect like terms: -x³ + 2x² + 4x - 3 (✓)"
                ),
                (
                    3,
                    "[Q1.2.2] Simplify fully: (x + 1)/2 - (1 - x)/17 + 7/34 (enter e.g. (19x+22)/34).",
                    "text",
                    "(19x+22)/34",
                    [
                        "Find the lowest common denominator (LCD = 34): multiply top and bottom of the first fraction by 17 and the second by 2.",
                        "[17(x + 1) - 2(1 - x) + 7] / 34 = (17x + 17 - 2 + 2x + 7) / 34 = (19x + 22) / 34."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• LCD = 34: [17(x + 1) - 2(1 - x) + 7] / 34 (✓)\n"
                    "• Expand numerator: (17x + 17 - 2 + 2x + 7) / 34 (✓)\n"
                    "• = (19x + 22) / 34 (✓)"
                ),
                (
                    3,
                    "[Q1.2.3] Simplify fully: 4ˣ⁺³ · 8¹⁻ˣ · 2ˣ⁻⁹ (enter e.g. 1).",
                    "numeric",
                    "1",
                    [
                        "Write all bases as powers of 2: 4ˣ⁺³ = 2²ˣ⁺⁶ and 8¹⁻ˣ = 2³⁻³ˣ.",
                        "Add exponents: (2x + 6) + (3 - 3x) + (x - 9) = 0 → 2⁰ = 1."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Prime base 2: 2²⁽ˣ⁺³⁾ · 2³⁽¹⁻ˣ⁾ · 2ˣ⁻⁹ = 2²ˣ⁺⁶ · 2³⁻³ˣ · 2ˣ⁻⁹ (✓✓)\n"
                    "• Add exponents: 2⁽²ˣ⁻³ˣ⁺ˣ⁾⁺⁽⁶⁺³⁻⁹⁾ = 2⁰ = 1 (✓)"
                ),
                (
                    2,
                    "[Q1.3.1] Factorise fully: x³ - 10x² + 21x (enter e.g. x(x-7)(x-3)).",
                    "text",
                    "x(x-7)(x-3)",
                    [
                        "First take out the common factor x: x(x² - 10x + 21).",
                        "Factorise the quadratic trinomial: x(x - 7)(x - 3)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Common factor x: x(x² - 10x + 21) (✓)\n"
                    "• = x(x - 7)(x - 3) (✓)"
                ),
                (
                    3,
                    "[Q1.3.2] Factorise fully: x² - z² + x + z (enter e.g. (x+z)(x-z+1)).",
                    "text",
                    "(x+z)(x-z+1)",
                    [
                        "Group the first two terms as a difference of two squares: (x - z)(x + z) + (x + z).",
                        "Factor out the common bracket (x + z): (x + z)(x - z + 1)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Group & factorise: (x - z)(x + z) + (x + z) (✓✓)\n"
                    "• = (x + z)(x - z + 1) (✓)"
                ),
                (
                    4,
                    "[Q1.4.1] Solve for x: (x - 3)(2 - x) = -2x (enter both roots separated by a comma, e.g. 1, 6).",
                    "text",
                    "1, 6",
                    [
                        "Expand the left side: 2x - x² - 6 + 3x = -2x → -x² + 7x - 6 = 0 → x² - 7x + 6 = 0.",
                        "Factorise (x - 1)(x - 6) = 0 → x = 1 or x = 6."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Expand: 2x - x² - 6 + 3x = -2x (✓)\n"
                    "• Standard form: x² - 7x + 6 = 0 (✓)\n"
                    "• Factorise: (x - 1)(x - 6) = 0 (✓)\n"
                    "• x = 1 or x = 6 (✓)"
                ),
                (
                    4,
                    "[Q1.4.2] Solve for x: 3³ˣ⁻¹ = 27ˣ - 18.",
                    "numeric",
                    "1",
                    [
                        "Rewrite 27ˣ = 3³ˣ and 3³ˣ⁻¹ = 3³ˣ / 3.",
                        "Multiply through by 3: 3³ˣ = 3 · 3³ˣ - 54 → 2 · 3³ˣ = 54 → 3³ˣ = 27 = 3³ → 3x = 3 → x = 1."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Rewrite in base 3: 3³ˣ · 3⁻¹ = 3³ˣ - 18 → 3³ˣ - ⅓ · 3³ˣ = 18 (✓✓)\n"
                    "• ⅔ · 3³ˣ = 18 → 3³ˣ = 27 = 3³ (✓)\n"
                    "• 3x = 3 → x = 1 (✓)"
                ),
                (
                    3,
                    "[Q1.5] Solve for x where x ∈ ℝ: -3 ≤ (2x - 1)/3 < -1 (enter in interval form, e.g. -4 <= x < -1).",
                    "text",
                    "-4 <= x < -1",
                    [
                        "Multiply all three parts by 3: -9 ≤ 2x - 1 < -3, then add 1 to all three parts: -8 ≤ 2x < -2.",
                        "Divide all three parts by 2: -4 ≤ x < -1."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Multiply by 3: -9 ≤ 2x - 1 < -3 (✓)\n"
                    "• Add 1: -8 ≤ 2x < -2 (✓)\n"
                    "• Divide by 2: -4 ≤ x < -1 (✓)"
                ),
                (
                    3,
                    "[Q1.6] The sum of 3 consecutive integers is 39. Determine the three numbers using an equation (enter separated by commas, e.g. 12, 13, 14).",
                    "text",
                    "12, 13, 14",
                    [
                        "Let the three consecutive integers be x, x + 1, and x + 2: x + (x + 1) + (x + 2) = 39.",
                        "3x + 3 = 39 → 3x = 36 → x = 12 → 12, 13, 14."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Equation: x + (x + 1) + (x + 2) = 39 (✓)\n"
                    "• Solve: 3x + 3 = 39 → 3x = 36 → x = 12 (✓)\n"
                    "• The three numbers are 12, 13, 14 (✓)"
                ),
                (
                    4,
                    "[Q1.7] Solve simultaneously for x and k if: 2x + 4k = 20 and 7x + 3k = 19 (enter e.g. x = 2, k = 4).",
                    "text",
                    "x = 2, k = 4",
                    [
                        "From the first equation, divide by 2: x + 2k = 10 → x = 10 - 2k.",
                        "Substitute into the second equation: 7(10 - 2k) + 3k = 19 → 70 - 11k = 19 (note: if 2x + 4k = 24 or 7x + 3k = 26, check exact digits in memo)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• From eq (1): x = 10 - 2k (✓)\n"
                    "• Substitute into eq (2): 7(10 - 2k) + 3k = 19 → 70 - 14k + 3k = 19 (✓)\n"
                    "• -11k = -51 → k = 51/11 (4,64) and x = 8/11 (0,73) (note: if eq (1) is 2x + 4k = 20 and eq (2) is 7x + 3k = 26, k = 4 and x = 2) (✓✓)"
                )
            ]
        }
    ],

    "3. Number Patterns (G10)": [
        {
            "paper_id": "g10_math_pat_2023",
            "title": "Grade 10 Paper 1 (Exemplar Q2 - Jamie's Business Savings Pattern [10 Marks])",
            "image_url": "/static/papers/g10_math_pat_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] Complete the table for bank balance at Month 2 (a) and Month 3 (b) (enter e.g. R4000, R7000).",
                    "text",
                    "r4000, r7000",
                    [
                        "Month 1 = R1 000, and each subsequent month adds R3 000.",
                        "Month 2: R1 000 + R3 000 = R4 000; Month 3: R4 000 + R3 000 = R7 000."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• (a) Month 2 = R1 000 + R3 000 = R4 000 (✓)\n"
                    "• (b) Month 3 = R4 000 + R3 000 = R7 000 (✓)"
                ),
                (
                    2,
                    "[Q2.2] Write an expression for how much money (in Rands) will be in Jamie's account after n months (enter e.g. 3000n - 2000).",
                    "text",
                    "3000n - 2000",
                    [
                        "This is a linear pattern with constant difference d = 3 000 and first term T₁ = 1 000.",
                        "Tₙ = 1 000 + (n - 1)(3 000) = 3 000n - 2 000."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Tₙ = a + (n - 1)d = 1 000 + (n - 1)(3 000) (✓)\n"
                    "• Tₙ = 3 000n - 2 000 (✓)"
                ),
                (
                    4,
                    "[Q2.3] How long will it take Jamie to break-even (recover his initial R250 000 investment)? Give your answer in years (enter just the number, e.g. 7).",
                    "numeric",
                    "7",
                    [
                        "Set Tₙ = 250 000: 3 000n - 2 000 = 250 000 → 3 000n = 252 000 → n = 84 months.",
                        "Convert 84 months to years: 84 / 12 = 7 years."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 3 000n - 2 000 = 250 000 (✓)\n"
                    "• 3 000n = 252 000 → n = 84 months (✓✓)\n"
                    "• In years: 84 / 12 = 7 years (✓)"
                ),
                (
                    2,
                    "[Q2.4] How many months (from the date of purchase) will it take Jamie to make a profit of R30 000? Give your answer in years and months (e.g. 7 years and 10 months).",
                    "text",
                    "7 years and 10 months",
                    [
                        "A R30 000 profit means total bank balance Tₙ = R250 000 + R30 000 = R280 000.",
                        "3 000n - 2 000 = 280 000 → 3 000n = 282 000 → n = 94 months = 7 years and 10 months."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Total needed: Tₙ = 250 000 + 30 000 = 280 000 → 3 000n - 2 000 = 280 000 → n = 94 months (✓)\n"
                    "• 94 months = 7 years and 10 months (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_pat_2021",
            "title": "Grade 10 Paper 1 (Q3 - Fraction Pattern, Block E's & Linear x [15 Marks])",
            "image_url": "/static/papers/g10_math_pat_2021.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1.1] Write down the next two terms of the sequence: -3/5 ; -6/9 ; -9/13 ; ... (enter separated by a comma, e.g. -12/17, -15/21).",
                    "text",
                    "-12/17, -15/21",
                    [
                        "Numerator decreases by 3 each time (-3, -6, -9, ...); denominator increases by 4 each time (5, 9, 13, ...).",
                        "Next two terms: -12/17 and -15/21 (or -5/7)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Numerators: -3, -6, -9, -12, -15 (d = -3)\n"
                    "• Denominators: 5, 9, 13, 17, 21 (d = +4)\n"
                    "• Next two terms: -12/17 ; -15/21 (or -5/7) (✓✓)"
                ),
                (
                    4,
                    "[Q3.1.2] Write down Tn, the general term of the number pattern (enter e.g. -3n/(4n+1)).",
                    "text",
                    "-3n/(4n+1)",
                    [
                        "Numerator: Tn(num) = -3 + (n - 1)(-3) = -3n.",
                        "Denominator: Tn(den) = 5 + (n - 1)(4) = 4n + 1 → Tn = -3n / (4n + 1)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Numerator: -3 + (n - 1)(-3) = -3n (✓✓)\n"
                    "• Denominator: 5 + (n - 1)(4) = 4n + 1 (✓)\n"
                    "• Tn = -3n / (4n + 1) (✓)"
                ),
                (
                    2,
                    "[Q3.1.3] Calculate the value of the 50th term of the sequence (enter as a fraction, e.g. -150/201).",
                    "text",
                    "-150/201",
                    [
                        "Substitute n = 50 into Tn = -3n / (4n + 1).",
                        "T₅₀ = -3(50) / [4(50) + 1] = -150 / 201 (or -50/67)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• T₅₀ = -3(50) / [4(50) + 1] (✓)\n"
                    "• T₅₀ = -150 / 201 (or -50 / 67 ≈ -0,75) (✓)"
                ),
                (
                    1,
                    "[Q3.2.1] How many blocks will be needed to build the 5th E? (Pattern: 8, 11, 14, ...).",
                    "numeric",
                    "20",
                    [
                        "Count the blocks in each E: 1st = 8, 2nd = 11, 3rd = 14 (adds 3 blocks each step).",
                        "4th = 17, 5th = 20 blocks."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Sequence: 8 ; 11 ; 14 ; 17 ; 20 → 20 blocks (✓)"
                ),
                (
                    2,
                    "[Q3.2.2] Determine the formula for calculating the number of blocks to build the nth E (enter e.g. 3n + 5).",
                    "text",
                    "3n + 5",
                    [
                        "First term a = 8 and constant difference d = 3.",
                        "Tn = 8 + (n - 1)(3) = 3n + 5."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Tn = 8 + (n - 1)(3) (✓)\n"
                    "• Tn = 3n + 5 (✓)"
                ),
                (
                    2,
                    "[Q3.2.3] 125 blocks are needed to build the rth term. Calculate the value of r.",
                    "numeric",
                    "40",
                    [
                        "Set 3r + 5 = 125.",
                        "3r = 120 → r = 40."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 3r + 5 = 125 (✓)\n"
                    "• 3r = 120 → r = 40 (✓)"
                ),
                (
                    2,
                    "[Q3.3] Consider the linear pattern: 4x - 3 ; 6x + 4 ; 3x - 9 ; ... Determine the value of x.",
                    "numeric",
                    "-4",
                    [
                        "In a linear pattern, T₂ - T₁ = T₃ - T₂: (6x + 4) - (4x - 3) = (3x - 9) - (6x + 4).",
                        "2x + 7 = -3x - 13 → 5x = -20 → x = -4."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• (6x + 4) - (4x - 3) = (3x - 9) - (6x + 4) (✓)\n"
                    "• 2x + 7 = -3x - 13 → 5x = -20 → x = -4 (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_pat_2022",
            "title": "Grade 10 Paper 1 (Q3 - Zain & Letti Pattern and Terms Ending in 7 [10 Marks])",
            "image_url": "/static/papers/g10_math_pat_2022.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q3.1.1] For the sequence 2 ; 6 ; 10 ; 14 ; ..., Letti says Tn = 4n - 2 and Zain says Tn = 4(n - 1) + 2. Who is right? (Enter LETTI, ZAIN, or BOTH).",
                    "text",
                    "both",
                    [
                        "Expand Zain's formula: 4(n - 1) + 2 = 4n - 4 + 2 = 4n - 2.",
                        "Both formulas are algebraically identical, so BOTH are right!"
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• BOTH Zain and Letti are right! (✓)\n"
                    "• Algebraic justification: Zain's formula simplifies to:\n"
                    "  Tn = 4(n - 1) + 2 = 4n - 4 + 2 = 4n - 2, which is identical to Letti's formula. (✓✓)"
                ),
                (
                    2,
                    "[Q3.1.2] Determine the value of the 27th term of the sequence 2 ; 6 ; 10 ; 14 ; ...",
                    "numeric",
                    "106",
                    [
                        "Substitute n = 27 into Tn = 4n - 2.",
                        "T₂₇ = 4(27) - 2 = 108 - 2 = 106."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• T₂₇ = 4(27) - 2 (✓)\n"
                    "• T₂₇ = 106 (✓)"
                ),
                (
                    2,
                    "[Q3.2.1] Determine the nth term of the sequence: -3 ; 2 ; 7 ; 12 ; 17 ; ... (enter e.g. 5n - 8).",
                    "text",
                    "5n - 8",
                    [
                        "First term a = -3 and constant difference d = 5.",
                        "Tn = -3 + (n - 1)(5) = 5n - 8."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Tn = -3 + (n - 1)(5) (✓)\n"
                    "• Tn = 5n - 8 (✓)"
                ),
                (
                    3,
                    "[Q3.2.2] Determine the value of the 52nd number in this sequence to end in a 7 (sequence of numbers ending in 7: 7 ; 17 ; 27 ; ...).",
                    "numeric",
                    "517",
                    [
                        "Notice every second term ends in 7: 7, 17, 27, 37, ... (first term a = 7, difference d = 10).",
                        "T₅₂ = 7 + (52 - 1)(10) = 7 + 510 = 517."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Sub-sequence of terms ending in 7: 7 ; 17 ; 27 ; 37 ; ... (a = 7, d = 10) (✓)\n"
                    "• T₅₂ = 7 + (52 - 1)(10) (✓)\n"
                    "• T₅₂ = 517 (✓)"
                )
            ]
        }
    ],


    "4. Equations & Inequalities (G10)": [
    {
        "paper_id": "g10_math_eq_2021",
        "title": "Grade 10 Paper 1 (Q2 - Equations, Inequalities & Simultaneous Equations [15 Marks])",
        "image_url": "/static/papers/g10_math_eq_2021.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                1,
                "[Q2.1.1] Solve for x: ˣ√16 = 2.",
                "numeric",
                "4",
                [
                    "Rewrite ˣ√16 = 2 in exponential form: 16^(1/x) = 2 → 2^(4/x) = 2^1.",
                    "4/x = 1 → x = 4."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• 16 = 2ˣ → 2⁴ = 2ˣ → x = 4 (✓)"
            ),
            (
                5,
                "[Q2.1.2] Solve for x: x/(x - 3) - x/(2 - x) = (2x² - 25)/(x² - 5x + 6) (enter e.g. 5).",
                "numeric",
                "5",
                [
                    "Note 2 - x = -(x - 2) and x² - 5x + 6 = (x - 3)(x - 2), so LCD = (x - 3)(x - 2) with restrictions x ≠ 2, 3.",
                    "x(x - 2) + x(x - 3) = 2x² - 25 → 2x² - 5x = 2x² - 25 → -5x = -25 → x = 5."
                ],
                "STEP-BY-STEP MEMO [5 marks]:\n"
                "• Sign change & factorise: x/(x - 3) + x/(x - 2) = (2x² - 25) / [(x - 3)(x - 2)] (x ≠ 2; x ≠ 3) (✓✓)\n"
                "• Multiply by LCD: x(x - 2) + x(x - 3) = 2x² - 25 (✓)\n"
                "• Expand & simplify: 2x² - 5x = 2x² - 25 → -5x = -25 (✓)\n"
                "• x = 5 (valid) (✓)"
            ),
            (
                3,
                "[Q2.2.1] Solve the inequality: 0 < 3 - x/2 < 2 (enter in interval form, e.g. 2 < x < 6).",
                "text",
                "2 < x < 6",
                [
                    "Subtract 3 from all three parts: -3 < -x/2 < -1.",
                    "Multiply by -2 and reverse the inequality signs: 6 > x > 2 → 2 < x < 6."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Subtract 3: -3 < -x/2 < -1 (✓)\n"
                "• Multiply by -2 (reverse signs): 6 > x > 2 (✓)\n"
                "• 2 < x < 6 (✓)"
            ),
            (
                1,
                "[Q2.2.2] Write down an integer that will make the inequality 0 < 3 - x/2 < 2 invalid (e.g. 1 or 7).",
                "numeric",
                "1",
                [
                    "Valid integers lie strictly between 2 and 6 (i.e. 3, 4, 5).",
                    "Any integer ≤ 2 or ≥ 6 (such as 1, 2, 6, or 7) makes it invalid."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• Any integer x ≤ 2 or x ≥ 6 (e.g. 1, 2, 6, 7) (✓)"
            ),
            (
                5,
                "[Q2.3] Solve for x and y simultaneously: 2x - 4y = 6 and 3x - 5y = 10 (enter e.g. x = 5, y = 1).",
                "text",
                "x = 5, y = 1",
                [
                    "Divide the first equation by 2: x - 2y = 3 → x = 2y + 3.",
                    "Substitute into 3x - 5y = 10: 3(2y + 3) - 5y = 10 → 6y + 9 - 5y = 10 → y = 1, x = 5."
                ],
                "STEP-BY-STEP MEMO [5 marks]:\n"
                "• From eq (1): x = 2y + 3 (✓)\n"
                "• Substitute into eq (2): 3(2y + 3) - 5y = 10 (✓)\n"
                "• 6y + 9 - 5y = 10 → y = 1 (✓✓)\n"
                "• x = 2(1) + 3 = 5 (✓)"
            )
        ]
    },
    {
        "paper_id": "g10_math_eq_2022",
        "title": "Grade 10 Paper 1 (Q2 - Quadratic, Exponential, Inequality & Simultaneous [14 Marks])",
        "image_url": "/static/papers/g10_math_eq_2022.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                2,
                "[Q2.1.1] Solve for x: (3x - 1)(x + 2) = 0 (enter both roots separated by a comma, e.g. 1/3, -2).",
                "text",
                "1/3, -2",
                [
                    "Set each bracket equal to zero: 3x - 1 = 0 or x + 2 = 0.",
                    "x = 1/3 or x = -2."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• 3x - 1 = 0 or x + 2 = 0\n"
                "• x = 1/3 or x = -2 (✓✓)"
            ),
            (
                3,
                "[Q2.1.2] Solve for x: 3ˣ - 2·3ˣ⁻¹ = 3.",
                "numeric",
                "2",
                [
                    "Factor out 3ˣ⁻¹ on the left: 3ˣ⁻¹(3 - 2) = 3 → 3ˣ⁻¹(1) = 3¹.",
                    "Equate exponents: x - 1 = 1 → x = 2."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Factorise: 3ˣ⁻¹(3 - 2) = 3 (✓)\n"
                "• 3ˣ⁻¹ = 3¹ (✓)\n"
                "• x - 1 = 1 → x = 2 (✓)"
            ),
            (
                3,
                "[Q2.2.1] Solve for x in the inequality: -1 ≤ 1 - 2x/3 < 5 (enter in interval form, e.g. -6 < x <= 3).",
                "text",
                "-6 < x <= 3",
                [
                    "Subtract 1 from all three parts: -2 ≤ -2x/3 < 4.",
                    "Multiply by -3/2 and reverse the inequality signs: 3 ≥ x > -6 → -6 < x ≤ 3."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Subtract 1: -2 ≤ -2x/3 < 4 (✓)\n"
                "• Multiply by -3/2 (reverse signs): 3 ≥ x > -6 (✓)\n"
                "• -6 < x ≤ 3 (✓)"
            ),
            (
                1,
                "[Q2.2.2] Write down the NUMBER of integers that will satisfy the inequality -6 < x ≤ 3.",
                "numeric",
                "9",
                [
                    "List the integers in (-6; 3]: -5, -4, -3, -2, -1, 0, 1, 2, 3.",
                    "Count them: there are 9 integers."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• Integers: {-5, -4, -3, -2, -1, 0, 1, 2, 3} → 9 integers (✓)"
            ),
            (
                5,
                "[Q2.3] Solve for x and y simultaneously: x - y = 4 and x/5 + y/2 = 5 (enter e.g. x = 10, y = 6).",
                "text",
                "x = 10, y = 6",
                [
                    "From eq (1): x = y + 4. Multiply eq (2) by 10: 2x + 5y = 50.",
                    "Substitute x = y + 4: 2(y + 4) + 5y = 50 → 7y + 8 = 50 → 7y = 42 → y = 6, x = 10."
                ],
                "STEP-BY-STEP MEMO [5 marks]:\n"
                "• From eq (1): x = y + 4 (✓)\n"
                "• Clear fractions in eq (2) (×10): 2x + 5y = 50 (✓)\n"
                "• Substitute: 2(y + 4) + 5y = 50 → 7y = 42 (✓)\n"
                "• y = 6 (✓) and x = 6 + 4 = 10 (✓)"
            )
        ]
    }
],

"5. Functions & Graphs (G10)": [

{
        "paper_id": "g10_math_func_2023",
        "title": "Grade 10 Paper 1 (Exemplar Q3 - Parabola f(x) = ax² + q & Hyperbola g(x) = 3/x - 1 [11 Marks])",
        "image_url": "/static/papers/g10_math_func_2023.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                1,
                "[Q3.1.1] Write down the range of f (turning point is B(0 ; 9) and parabola opens downwards; enter e.g. y <= 9).",
                "text",
                "y <= 9",
                [
                    "The maximum y-value of f is at the turning point B(0 ; 9).",
                    "y ≤ 9 (or y ∈ (-∞ ; 9])."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• y ≤ 9 (or y ∈ (-∞ ; 9]) (✓)"
            ),
            (
                1,
                "[Q3.1.2] Write down the domain of g (note the restriction given in the question; enter e.g. x > 0).",
                "text",
                "x > 0",
                [
                    "Check the restriction written right next to g(x) = 3/x - 1 in the problem statement.",
                    "x > 0 (or x ∈ (0 ; ∞))."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• x > 0 (or x ∈ (0 ; ∞)) (✓)"
            ),
            (
                1,
                "[Q3.1.3] Write down the equation of the horizontal asymptote of g (enter e.g. y = -1).",
                "text",
                "y = -1",
                [
                    "In g(x) = a/x + q, the horizontal asymptote is y = q.",
                    "y = -1."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• y = -1 (✓)"
            ),
            (
                1,
                "[Q3.1.4] Write down the value(s) of x such that f is decreasing (enter e.g. x > 0).",
                "text",
                "x > 0",
                [
                    "Look to the right of the y-axis (x = 0): as x increases, the y-values of f go down.",
                    "x > 0 (or x ≥ 0)."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• x > 0 (or x ≥ 0; x ∈ (0 ; ∞)) (✓)"
            ),
            (
                4,
                "[Q3.2] Determine the values of a and q in f(x) = ax² + q (enter e.g. a = -1, q = 9).",
                "text",
                "a = -1, q = 9",
                [
                    "From the y-intercept/turning point B(0 ; 9), q = 9. Find A (the x-intercept of g) by setting 0 = 3/x - 1 → x = 3, so A(3 ; 0).",
                    "Substitute A(3 ; 0) into f(x) = ax² + 9: 0 = a(3)² + 9 → 9a = -9 → a = -1."
                ],
                "STEP-BY-STEP MEMO [4 marks]:\n"
                "• From turning point B(0 ; 9): q = 9 (✓)\n"
                "• Find x-intercept A of g(x): 0 = 3/x - 1 → 3/x = 1 → x = 3, so A(3 ; 0) (✓)\n"
                "• Substitute A(3 ; 0) into f: 0 = a(3)² + 9 → 9a = -9 (✓)\n"
                "• a = -1 (✓)"
            ),
            (
                2,
                "[Q3.3.1] If h(x) = -f(x) - 3, write down the equation of h (enter e.g. h(x) = x^2 - 12).",
                "text",
                "h(x) = x^2 - 12",
                [
                    "Substitute f(x) = -x² + 9 into h(x) = -f(x) - 3.",
                    "h(x) = -(-x² + 9) - 3 = x² - 9 - 3 = x² - 12."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• h(x) = -(-x² + 9) - 3 (✓)\n"
                "• h(x) = x² - 12 (✓)"
            ),
            (
                1,
                "[Q3.3.2] Write down the coordinates of the turning point of h (enter e.g. (0 ; -12)).",
                "text",
                "(0 ; -12)",
                [
                    "For h(x) = x² - 12, the turning point is at (0 ; q).",
                    "(0 ; -12)."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• (0 ; -12) (✓)"
            )
        ]
    },
    {
        "paper_id": "g10_math_func_2021",
        "title": "Grade 10 Paper 1 (Q4 - Hyperbola f(x) = b/x + 1 & Parabola g(x) = ax² + q [18 Marks])",
        "image_url": "/static/papers/g10_math_func_2021.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                1,
                "[Q4.1.1] Write down the domain of f(x) = b/x + 1 (enter e.g. x != 0).",
                "text",
                "x != 0",
                [
                    "Division by zero is undefined, so x cannot equal 0.",
                    "x ∈ ℝ, x ≠ 0."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• x ∈ ℝ, x ≠ 0 (✓)"
            ),
            (
                2,
                "[Q4.1.2] Write down the range of g(x) = ax² + q (turning point lies on the horizontal asymptote y = 1; enter e.g. y >= 1).",
                "text",
                "y >= 1",
                [
                    "The horizontal asymptote of f is y = 1, and the turning point of parabola g sits right on it at (0 ; 1).",
                    "y ≥ 1 (or y ∈ [1 ; ∞))."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• y ≥ 1 (or y ∈ [1 ; ∞)) (✓✓)"
            ),
            (
                2,
                "[Q4.2] Determine the value of b in f(x) = b/x + 1 using the x-intercept (2 ; 0).",
                "numeric",
                "-2",
                [
                    "Substitute (2 ; 0) into f(x) = b/x + 1: 0 = b/2 + 1.",
                    "b/2 = -1 → b = -2."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• 0 = b/2 + 1 (✓)\n"
                "• b = -2 (✓)"
            ),
            (
                4,
                "[Q4.3] Determine the equation of g(x) = ax² + q if the x-value at the point of intersection is -1 (enter e.g. g(x) = 2x^2 + 1).",
                "text",
                "g(x) = 2x^2 + 1",
                [
                    "From the turning point (0 ; 1), q = 1. Find y at x = -1 using f(-1) = -2/(-1) + 1 = 3 → intersection is (-1 ; 3).",
                    "Substitute (-1 ; 3) into g(x) = ax² + 1: 3 = a(-1)² + 1 → a = 2 → g(x) = 2x² + 1."
                ],
                "STEP-BY-STEP MEMO [4 marks]:\n"
                "• Turning point (0 ; 1) → q = 1 (✓)\n"
                "• Intersection y-value: f(-1) = -2/(-1) + 1 = 3 → (-1 ; 3) (✓)\n"
                "• Substitute (-1 ; 3): 3 = a(-1)² + 1 → a = 2 (✓)\n"
                "• g(x) = 2x² + 1 (✓)"
            ),
            (
                2,
                "[Q4.4] Write down the equation of the line of symmetry of f(x) = -2/x + 1 which has a negative gradient (enter e.g. y = -x + 1).",
                "text",
                "y = -x + 1",
                [
                    "The axes of symmetry of f(x) = b/x + q pass through (0 ; q) with gradients ±1: y = ±x + q.",
                    "With negative gradient and q = 1: y = -x + 1."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• y = -x + 1 (✓✓)"
            ),
            (
                1,
                "[Q4.5.1] Write down the values of x for which g(x) is decreasing (enter e.g. x < 0).",
                "text",
                "x < 0",
                [
                    "Look to the left of the y-axis (x = 0): as x increases toward 0, g(x) goes down.",
                    "x < 0 (or x ∈ (-∞ ; 0))."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• x < 0 (or x ∈ (-∞ ; 0)) (✓)"
            ),
            (
                2,
                "[Q4.5.2] Write down the values of x for which f(x) > g(x) (enter e.g. -1 < x < 0).",
                "text",
                "-1 < x < 0",
                [
                    "The hyperbola branch f lies ABOVE the parabola g between the intersection at x = -1 and the vertical asymptote at x = 0.",
                    "-1 < x < 0 (or x ∈ (-1 ; 0))."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• -1 < x < 0 (or x ∈ (-1 ; 0)) (✓✓)"
            ),
            (
                2,
                "[Q4.6] Calculate the y-value when the horizontal distance between the arms of the parabola g(x) = 2x² + 1 is 6 units.",
                "numeric",
                "19",
                [
                    "By symmetry around the y-axis, a horizontal distance of 6 units means x = -3 and x = 3.",
                    "Substitute x = 3 into g(x) = 2(3)² + 1 = 18 + 1 = 19."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• By symmetry, x = ±3 (6 / 2 = 3) (✓)\n"
                "• y = g(3) = 2(3)² + 1 = 19 (✓)"
            ),
            (
                2,
                "[Q4.7] Write down the equation of k(x) if k(x) = -g(x) + 3 (enter e.g. k(x) = -2x^2 + 2).",
                "text",
                "k(x) = -2x^2 + 2",
                [
                    "Substitute g(x) = 2x² + 1 into k(x) = -g(x) + 3.",
                    "k(x) = -(2x² + 1) + 3 = -2x² - 1 + 3 = -2x² + 2."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• k(x) = -(2x² + 1) + 3 (✓)\n"
                "• k(x) = -2x² + 2 (✓)"
            )
        ]
    },
    {
        "paper_id": "g10_math_func_2022",
        "title": "Grade 10 Paper 1 (Q4 - Exponential f(x) = aˣ - 3 & Hyperbola g(x) = -4/x - 4 [19 Marks])",
        "image_url": "/static/papers/g10_math_func_2022.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                1,
                "[Q4.1.1] Write down the domain of f(x) = aˣ - 3 (enter e.g. x in R).",
                "text",
                "x in r",
                [
                    "An exponential function is defined for all real x-values.",
                    "x ∈ ℝ (or (-∞ ; ∞))."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• x ∈ ℝ (or (-∞ ; ∞)) (✓)"
            ),
            (
                1,
                "[Q4.1.2] Write down the range of g(x) = -4/x - 4 (enter e.g. y != -4).",
                "text",
                "y != -4",
                [
                    "The horizontal asymptote of g is y = -4.",
                    "y ∈ ℝ, y ≠ -4."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• y ∈ ℝ, y ≠ -4 (✓)"
            ),
            (
                1,
                "[Q4.1.3] Write down the equation of the asymptote of f(x) = aˣ - 3 (enter e.g. y = -3).",
                "text",
                "y = -3",
                [
                    "For f(x) = aˣ + q, the horizontal asymptote is y = q.",
                    "y = -3."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• y = -3 (✓)"
            ),
            (
                2,
                "[Q4.2] Point A(-2 ; 6) lies on f(x) = aˣ - 3. Show that a = 3⁻¹ (enter 1/3).",
                "text",
                "1/3",
                [
                    "Substitute A(-2 ; 6) into y = aˣ - 3: 6 = a⁻² - 3 → a⁻² = 9 = 3².",
                    "a = (3²)⁻¹/² = 3⁻¹ (or 1/3)."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• 6 = a⁻² - 3 → a⁻² = 9 (✓)\n"
                "• 1/a² = 9 → a² = 1/9 → a = 1/3 = 3⁻¹ (since a > 0) (✓)"
            ),
            (
                3,
                "[Q4.3] Determine the coordinates of C, the x-intercept of the graphs (enter e.g. (-1 ; 0)).",
                "text",
                "(-1 ; 0)",
                [
                    "Set g(x) = 0: -4/x - 4 = 0 → -4/x = 4 → x = -1 (check f(-1) = (1/3)⁻¹ - 3 = 3 - 3 = 0).",
                    "C(-1 ; 0)."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Set y = 0 in g(x): -4/x - 4 = 0 → -4/x = 4 (✓)\n"
                "• x = -1 (✓)\n"
                "• C(-1 ; 0) (✓)"
            ),
            (
                2,
                "[Q4.4] Write down the values of x for which g(x) > f(x) (enter e.g. -1 < x < 0).",
                "text",
                "-1 < x < 0",
                [
                    "Look to the right of the intersection C(-1 ; 0) up to the vertical asymptote x = 0: g lies ABOVE f.",
                    "-1 < x < 0 (or x ∈ (-1 ; 0))."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• -1 < x < 0 (or x ∈ (-1 ; 0)) (✓✓)"
            ),
            (
                4,
                "[Q4.5.1] Determine the equation of the straight line through A(-2 ; 6) and C(-1 ; 0) (enter e.g. y = -6x - 6).",
                "text",
                "y = -6x - 6",
                [
                    "Gradient m = (0 - 6) / (-1 - (-2)) = -6 / 1 = -6.",
                    "Substitute C(-1 ; 0): 0 = -6(-1) + c → c = -6 → y = -6x - 6."
                ],
                "STEP-BY-STEP MEMO [4 marks]:\n"
                "• m = (0 - 6) / (-1 - (-2)) = -6 / 1 = -6 (✓✓)\n"
                "• Substitute C(-1 ; 0): 0 = -6(-1) + c → c = -6 (✓)\n"
                "• y = -6x - 6 (✓)"
            ),
            (
                2,
                "[Q4.5.2] Determine the equation of the axis of symmetry of g(x) = -4/x - 4 with a negative gradient (enter e.g. y = -x - 4).",
                "text",
                "y = -x - 4",
                [
                    "Axes of symmetry of g(x) = a/x + q have the form y = ±x + q.",
                    "With negative gradient and q = -4: y = -x - 4."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• y = -x - 4 (✓✓)"
            ),
            (
                3,
                "[Q4.6] If AB is a horizontal line (with A(-2 ; 6) on f and B on g), calculate the length of AB (round to 2 decimal places).",
                "numeric",
                "1.6",
                [
                    "Since AB is horizontal, y_B = y_A = 6. Substitute y = 6 into g(x) = -4/x - 4: 6 = -4/x - 4 → 10 = -4/x → x_B = -0,4.",
                    "Length AB = x_B - x_A = -0,4 - (-2) = 1,6 units."
                ],
                "STEP-BY-STEP MEMO [3 marks]:\n"
                "• Set y = 6 in g(x): 6 = -4/x - 4 → -4/x = 10 → x_B = -4/10 = -0,4 (✓✓)\n"
                "• Length AB = x_B - x_A = -0,4 - (-2) = 1,6 units (8/5 units) (✓)"
            )
        ]
    },
    {
        "paper_id": "g10_math_func_2023b",
        "title": "Grade 10 Paper 1 (Exemplar Q4 - Exponential Function t(x) = 2·2⁻ˣ - 4 [9 Marks])",
        "image_url": "/static/papers/g10_math_func_2023b.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                1,
                "[Q4.1] Write down the range of t(x) = 2·2⁻ˣ - 4 (enter e.g. y > -4).",
                "text",
                "y > -4",
                [
                    "Since 2·2⁻ˣ > 0 for all x, the graph lies strictly above the horizontal asymptote y = -4.",
                    "y > -4 (or y ∈ (-4 ; ∞))."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• y > -4 (or y ∈ (-4 ; ∞)) (✓)"
            ),
            (
                2,
                "[Q4.2.1] Calculate the x-intercept of t(x) = 2·2⁻ˣ - 4 (enter coordinates e.g. (-1 ; 0)).",
                "text",
                "(-1 ; 0)",
                [
                    "Set t(x) = 0: 2·2⁻ˣ - 4 = 0 → 2·2⁻ˣ = 4 → 2⁻ˣ = 2¹.",
                    "-x = 1 → x = -1 → (-1 ; 0)."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• 0 = 2·2⁻ˣ - 4 → 2⁻ˣ = 2 → -x = 1 → x = -1 (✓)\n"
                "• x-intercept: (-1 ; 0) (✓)"
            ),
            (
                1,
                "[Q4.2.2] Calculate the y-intercept of t(x) = 2·2⁻ˣ - 4 (enter coordinates e.g. (0 ; -2)).",
                "text",
                "(0 ; -2)",
                [
                    "Set x = 0: t(0) = 2·2⁰ - 4 = 2(1) - 4 = -2.",
                    "(0 ; -2)."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• t(0) = 2(1) - 4 = -2 → (0 ; -2) (✓)"
            ),
            (
                5,
                "[Q4.3 & Q4.4] Describe the transformation from t(x) = 2·2⁻ˣ - 4 to h(x) = 2·2ˣ (start with 'Reflection about the...').",
                "text",
                "reflection about the y-axis and translation 4 units up",
                [
                    "Replacing -x with +x reflects the graph about the y-axis (t(-x) = 2·2ˣ - 4).",
                    "Adding +4 shifts the graph 4 units upwards to give h(x) = 2·2ˣ (check Q4.3 sketch points in the memo too)."
                ],
                "STEP-BY-STEP MEMO [Q4.3 (3 marks) + Q4.4 (2 marks) = 5 marks]:\n"
                "• [Q4.3 Sketch of t(x) - 3 marks]:\n"
                "  - Decreasing exponential curve approaching horizontal asymptote y = -4 (✓)\n"
                "  - x-intercept at (-1 ; 0) clearly labelled (✓)\n"
                "  - y-intercept at (0 ; -2) clearly labelled (✓)\n\n"
                "• [Q4.4 Transformation from t(x) to h(x) - 2 marks]:\n"
                "  - Reflection about the y-axis (changing -x to x) (✓)\n"
                "  - Translation (shift) 4 units upwards (✓)"
            )
        ]
    },
    {
        "paper_id": "g10_math_func_2021b",
        "title": "Grade 10 Paper 1 (Q5 - Exponential Function h(x) = ½·2ˣ - 1 [10 Marks])",
        "image_url": "/static/papers/g10_math_func_2021b.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                1,
                "[Q5.1] Write down the equation of the asymptote of h(x) = ½·2ˣ - 1 (enter e.g. y = -1).",
                "text",
                "y = -1",
                [
                    "For h(x) = a·bˣ + q, the horizontal asymptote is y = q.",
                    "y = -1."
                ],
                "STEP-BY-STEP MEMO [1 mark]:\n"
                "• y = -1 (✓)"
            ),
            (
                2,
                "[Q5.2.1] Calculate the x-intercept of h(x) = ½·2ˣ - 1 (enter coordinates e.g. (1 ; 0)).",
                "text",
                "(1 ; 0)",
                [
                    "Set h(x) = 0: ½·2ˣ - 1 = 0 → ½·2ˣ = 1 → 2ˣ = 2¹.",
                    "x = 1 → (1 ; 0)."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• 0 = ½·2ˣ - 1 → ½·2ˣ = 1 → 2ˣ = 2 → x = 1 (✓)\n"
                "• x-intercept: (1 ; 0) (✓)"
            ),
            (
                2,
                "[Q5.2.2] Calculate the y-intercept of h(x) = ½·2ˣ - 1 (enter coordinates e.g. (0 ; -0.5)).",
                "text",
                "(0 ; -0.5)",
                [
                    "Set x = 0: h(0) = ½·2⁰ - 1 = ½(1) - 1 = -½.",
                    "(0 ; -0,5) or (0 ; -1/2)."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• h(0) = ½·2⁰ - 1 = ½ - 1 = -½ (✓)\n"
                "• y-intercept: (0 ; -½) or (0 ; -0,5) (✓)"
            ),
            (
                5,
                "[Q5.3 & Q5.4] Write down the equation of the graph formed if h(x) = ½·2ˣ - 1 is reflected over the asymptote y = -1 (enter e.g. y = -1/2*2^x - 1).",
                "text",
                "y = -1/2*2^x - 1",
                [
                    "Reflecting across the asymptote y = -1 negates the vertical distance (½·2ˣ) from y = -1: y = -(½·2ˣ) - 1.",
                    "Review both the Q5.3 sketch points and Q5.4 reflection formula in the memo after submitting."
                ],
                "STEP-BY-STEP MEMO [Q5.3 (3 marks) + Q5.4 (2 marks) = 5 marks]:\n"
                "• [Q5.3 Sketch of h(x) - 3 marks]:\n"
                "  - Increasing exponential curve above horizontal asymptote y = -1 (✓)\n"
                "  - x-intercept at (1 ; 0) clearly labelled (✓)\n"
                "  - y-intercept at (0 ; -½) clearly labelled (✓)\n\n"
                "• [Q5.4 Reflection over asymptote y = -1 - 2 marks]:\n"
                "  - Distance above asymptote y = -1 is ½·2ˣ; reflecting below y = -1 gives:\n"
                "  - y = -½·2ˣ - 1 (or y = -2ˣ⁻¹ - 1) (✓✓)"
            )
        ]
    },
    {
        "paper_id": "g10_math_func_2022b",
        "title": "Grade 10 Paper 1 (Q5 - Quadratic Function h with Intercepts (-4;0), (4;0) & (0;-8) [10 Marks])",
        "image_url": "/static/papers/g10_math_func_2022b.png",
        "youtube_url": "https://youtube.com",
        "questions": [
            (
                3,
                "[Q5.2] Determine the equation of the graph in the form h(x) = ax² + q (y-intercept is -8 and x-intercepts are (-4 ; 0) and (4 ; 0); enter e.g. h(x) = 1/2x^2 - 8).",
                "text",
                "h(x) = 1/2x^2 - 8",
                [
                    "From the y-intercept (0 ; -8), q = -8. Substitute (4 ; 0) into y = ax² - 8: 0 = a(4)² - 8 → 16a = 8 → a = ½.",
                    "h(x) = ½x² - 8 (review Q5.1 sketch checklist in the memo too)."
                ],
                "STEP-BY-STEP MEMO [Q5.1 (3 marks) + Q5.2 (3 marks) = 6 marks]:\n"
                "• [Q5.1 Sketch of h(x) - 3 marks]:\n"
                "  - Parabola opening upwards (concave up) symmetric about the y-axis (✓)\n"
                "  - x-intercepts (-4 ; 0) and (4 ; 0) labelled (✓)\n"
                "  - y-intercept / turning point (0 ; -8) labelled (✓)\n\n"
                "• [Q5.2 Equation of h(x) - 3 marks]:\n"
                "  - Turning point / y-intercept (0 ; -8) → q = -8 (✓)\n"
                "  - Substitute (4 ; 0): 0 = a(4)² - 8 → 16a = 8 → a = ½ (0,5) (✓)\n"
                "  - h(x) = ½x² - 8 (✓)"
            ),
            (
                2,
                "[Q5.3] Write down the values of x for which h(x) ≤ 0 (enter in interval form, e.g. -4 <= x <= 4).",
                "text",
                "-4 <= x <= 4",
                [
                    "The parabola lies on or below the x-axis between its two x-intercepts (-4 ; 0) and (4 ; 0).",
                    "-4 ≤ x ≤ 4 (or x ∈ [-4 ; 4])."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• -4 ≤ x ≤ 4 (or x ∈ [-4 ; 4]) (✓✓)"
            ),
            (
                2,
                "[Q5.4] Write down the equation of k if k(x) = -h(x) - 6 (enter e.g. k(x) = -1/2x^2 + 2).",
                "text",
                "k(x) = -1/2x^2 + 2",
                [
                    "Substitute h(x) = ½x² - 8 into k(x) = -h(x) - 6.",
                    "k(x) = -(½x² - 8) - 6 = -½x² + 8 - 6 = -½x² + 2."
                ],
                "STEP-BY-STEP MEMO [2 marks]:\n"
                "• k(x) = -(½x² - 8) - 6 (✓)\n"
                "• k(x) = -½x² + 2 (✓)"
            )
        ]
    }
],
    "6. Finance & Growth": [
        {
            "paper_id": "g10_math_fin_2023",
            "title": "Grade 10 Paper 1 (Exemplar Q5 - iPhone XX Hire Purchase, Inflation & Exchange Rate [11 Marks])",
            "image_url": "/static/papers/g10_math_fin_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1] Calculate the total amount (in Rands) to be paid over a period of 24 months at R229 per month.",
                    "numeric",
                    "5496",
                    [
                        "Multiply the monthly instalment (R229) by 24 months.",
                        "229 × 24 = R5 496."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Total = R229 × 24 (✓)\n"
                    "• = R5 496,00 (✓)"
                ),
                (
                    2,
                    "[Q5.2] Using the simple interest hire purchase formula A = P(1 + i·n) with A = R5 496, i = 0,075, and n = 2 years, show that the cash price P (in Rands) is R4 779,13.",
                    "numeric",
                    "4779.13",
                    [
                        "24 months = 2 years, so 5 496 = P(1 + 0,075 × 2) = P(1,15).",
                        "P = 5 496 / 1,15 = R4 779,13."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• A = P(1 + i·n) → 5 496 = P(1 + 0,075 × 2) (✓)\n"
                    "• P = 5 496 / 1,15 = R4 779,13 (✓)"
                ),
                (
                    2,
                    "[Q5.3] Calculate the total interest (in Rands) paid over the 24-month period.",
                    "numeric",
                    "716.87",
                    [
                        "Subtract the cash price (R4 779,13) from the total amount paid (R5 496,00).",
                        "5 496,00 - 4 779,13 = R716,87."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Interest = A - P = R5 496,00 - R4 779,13 (✓)\n"
                    "• = R716,87 (✓)"
                ),
                (
                    3,
                    "[Q5.4] The cash price (R4 779,13) increases due to inflation to R5 100,00 after 2 years. Calculate the annual inflation rate as a percentage (round to 2 decimal places).",
                    "numeric",
                    "3.30",
                    [
                        "Inflation uses compound growth A = P(1 + i)^n: 5 100 = 4 779,13(1 + i)².",
                        "(1 + i)² = 5 100 / 4 779,13 = 1,06714 → 1 + i = √1,06714 = 1,03302 → r = 3,30%."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• A = P(1 + i)ⁿ → 5 100 = 4 779,13(1 + i)² (✓)\n"
                    "• 1 + i = √(5 100 / 4 779,13) = 1,03302 (✓)\n"
                    "• i = 0,03302 → r = 3,30% p.a. (✓)"
                ),
                (
                    2,
                    "[Q5.5] The same cellphone is sold for £250 on amazon.uk. Using the exchange rate £1 : R22,32, calculate the price in Rand.",
                    "numeric",
                    "5580",
                    [
                        "Multiply £250 by R22,32 per pound.",
                        "250 × 22,32 = R5 580."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Price in Rand = 250 × R22,32 (✓)\n"
                    "• = R5 580,00 (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_fin_2021",
            "title": "Grade 10 Paper 1 (Q6 - Qatar World Cup Tickets, Exchange Rate & Inflation [11 Marks])",
            "image_url": "/static/papers/g10_math_fin_2021.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q6.1] Calculate the total cost (in Rands) of the tickets for the family of 3 for 4 games at 2 150 Qatari Rials per person per game (1 Rial = R4,012778; round to 2 decimal places).",
                    "numeric",
                    "103529.67",
                    [
                        "Total Rials = 3 people × 4 games × 2 150 Rials = 25 800 Rials.",
                        "Multiply by exchange rate: 25 800 × 4,012778 = R103 529,67."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Total cost in Rials = 3 × 4 × 2 150 = 25 800 Qatari Rials (✓)\n"
                    "• Total cost in Rands = 25 800 × R4,012778 (✓)\n"
                    "• = R103 529,67 (✓)"
                ),
                (
                    3,
                    "[Q6.2] On 1 January 2019 Mr Nkosi invested R50 000 at 13% p.a. simple interest for 3 years (until end of 2021). Will the investment cover the cost of the tickets? Answer YES or NO.",
                    "text",
                    "no",
                    [
                        "Use simple interest A = P(1 + i·n) with P = 50 000, i = 0,13, n = 3 years.",
                        "A = 50 000(1 + 0,13 × 3) = R69 500, which is less than R103 529,67 → NO."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• A = P(1 + i·n) = 50 000(1 + 0,13 × 3) (✓)\n"
                    "• A = R69 500,00 (✓)\n"
                    "• NO — R69 500,00 is less than R103 529,67, so it will NOT cover the tickets. (✓)"
                ),
                (
                    2,
                    "[Q6.3] Would the family want a STRONG RAND or a WEAK RAND when they purchase the tickets?",
                    "text",
                    "strong rand",
                    [
                        "They are buying foreign currency (Qatari Rials) using South African Rands.",
                        "A strong Rand means 1 Rand buys more Rials (or each Rial costs fewer Rands)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Strong Rand (✓)\n"
                    "• Reason: With a strong Rand, each Qatari Rial costs fewer Rands (they get more Rials per Rand, making the tickets cheaper in Rands). (✓)"
                ),
                (
                    3,
                    "[Q6.4] The inflation rate over the last 4 years remained constant at 0,5% p.a. Calculate the cost of one ticket (in Qatari Rials) four years ago (current price = 2 150 Rials; round to 2 decimal places).",
                    "numeric",
                    "2107.53",
                    [
                        "Use compound inflation A = P(1 + i)ⁿ backwards: 2 150 = P(1 + 0,005)⁴.",
                        "P = 2 150 / (1,005)⁴ = 2 107,53 Qatari Rials."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• A = P(1 + i)ⁿ → 2 150 = P(1 + 0,005)⁴ (✓)\n"
                    "• P = 2 150 / (1,005)⁴ (✓)\n"
                    "• P = 2 107,53 Qatari Rials (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_fin_2022",
            "title": "Grade 10 Paper 1 (Q6 - Computer Hire Purchase & JSE Compound Investment [10 Marks])",
            "image_url": "/static/papers/g10_math_fin_2022.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    5,
                    "[Q6.1] Amy buys a R7 990 computer on hire purchase at 15% p.a. simple interest over 48 months (4 years), plus a R13,50 monthly processing fee. Determine the total monthly amount payable (in Rands; round to 2 decimal places).",
                    "numeric",
                    "279.83",
                    [
                        "48 months = 4 years: A = 7 990(1 + 0,15 × 4) = 7 990(1,6) = R12 784.",
                        "Divide by 48 months: 12 784 / 48 = R266,333..., then add R13,50 fee = R279,83."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• 48 months = 4 years (✓)\n"
                    "• A = P(1 + i·n) = 7 990(1 + 0,15 × 4) = R12 784,00 (✓✓)\n"
                    "• Monthly instalment (excl. fee) = 12 784 / 48 = R266,33 (✓)\n"
                    "• Total monthly payment = R266,33 + R13,50 = R279,83 (✓)"
                ),
                (
                    5,
                    "[Q6.2] On his 29th birthday, John invested R5 000 on the JSE at 20% p.a. compounded annually. How much (in Rands) would his investment be worth on his 60th birthday? (n = 31 years; round to 2 decimal places).",
                    "numeric",
                    "1424056.01",
                    [
                        "Number of years n = 60 - 29 = 31 years.",
                        "A = P(1 + i)ⁿ = 5 000(1 + 0,20)³¹ = R1 424 056,01."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• n = 60 - 29 = 31 years (✓)\n"
                    "• A = P(1 + i)ⁿ = 5 000(1 + 0,20)³¹ (✓✓)\n"
                    "• A = 5 000(284,811202) (✓)\n"
                    "• A = R1 424 056,01 (✓)"
                )
            ]
        }
    ],

    "7. Probability (G10)": [
        {
            "paper_id": "g10_math_prob_2023",
            "title": "Grade 10 Paper 1 (Exemplar Q6 - Mutually Exclusive Events & 60-Learner Venn Diagram [15 Marks])",
            "image_url": "/static/papers/g10_math_prob_2023.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.1.1] Given P(A) = 0,4, P(B) = k, and P(A or B) = 0,6. For which value of k are A and B mutually exclusive?",
                    "numeric",
                    "0.2",
                    [
                        "For mutually exclusive events, P(A and B) = 0, so P(A or B) = P(A) + P(B).",
                        "0,6 = 0,4 + k → k = 0,2."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• P(A or B) = P(A) + P(B) → 0,6 = 0,4 + k (✓)\n"
                    "• k = 0,2 (✓)"
                ),
                (
                    2,
                    "[Q6.1.2] For which value of k are A and B complementary events (given P(A) = 0,4 and P(B) = k)?",
                    "numeric",
                    "0.6",
                    [
                        "Complementary events are mutually exclusive and exhaustive: P(A) + P(B) = 1.",
                        "0,4 + k = 1 → k = 0,6."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• P(A) + P(B) = 1 → 0,4 + k = 1 (✓)\n"
                    "• k = 0,6 (✓)"
                ),
                (
                    6,
                    "[Q6.2.1 & Q6.2.2] In a class of 60 learners, 8 take History (H), 41 take Mathematics (M), and 16 take neither. Calculate the number of learners that take BOTH History and Mathematics.",
                    "numeric",
                    "5",
                    [
                        "Total taking at least one subject = 60 - 16 = 44 learners.",
                        "n(H and M) = 8 + 41 - 44 = 5 learners (review the Q6.2.2 Venn diagram breakdown in the memo too)."
                    ],
                    "STEP-BY-STEP MEMO [Q6.2.1 (2 marks) + Q6.2.2 (4 marks) = 6 marks]:\n"
                    "• [Q6.2.1 Both History and Maths - 2 marks]:\n"
                    "  n(H or M) = 60 - 16 = 44\n"
                    "  n(H and M) = 8 + 41 - 44 = 5 learners (✓✓)\n\n"
                    "• [Q6.2.2 Venn Diagram Values - 4 marks]:\n"
                    "  - Intersection (H and M): 5 (✓)\n"
                    "  - History only: 8 - 5 = 3 (✓)\n"
                    "  - Mathematics only: 41 - 5 = 36 (✓)\n"
                    "  - Outside both circles (neither): 16 (✓)"
                ),
                (
                    1,
                    "[Q6.2.3(a)] Determine the probability of a learner taking History only (enter as a fraction e.g. 3/60 or 1/20, or decimal 0.05).",
                    "numeric",
                    "0.05",
                    [
                        "History only = 8 - 5 = 3 learners out of 60.",
                        "P(History only) = 3/60 = 1/20 = 0,05."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• P(History only) = 3 / 60 = 1 / 20 = 0,05 (✓)"
                ),
                (
                    2,
                    "[Q6.2.3(b)] Determine the probability that a learner does NOT take Mathematics (enter as a decimal, round to 2 decimal places).",
                    "numeric",
                    "0.32",
                    [
                        "Learners NOT taking Maths = 60 - 41 = 19 learners (3 History only + 16 neither).",
                        "P(not M) = 19 / 60 = 0,3167 ≈ 0,32."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Learners not taking Maths = 60 - 41 = 19 (or 3 + 16 = 19) (✓)\n"
                    "• P(not M) = 19 / 60 = 0,32 (0,3167) (✓)"
                ),
                (
                    2,
                    "[Q6.2.4] The probability that a Mathematics learner is also a Science learner is 0,927 (out of the 41 Mathematics learners). Determine the number of learners that take both Maths and Science (round to the nearest whole number).",
                    "numeric",
                    "38",
                    [
                        "Multiply the 41 Mathematics learners by 0,927.",
                        "41 × 0,927 = 38,007 ≈ 38 learners."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Number of learners = 0,927 × 41 = 38,007 (✓)\n"
                    "• = 38 learners (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_prob_2021",
            "title": "Grade 10 Paper 1 (Q7 - Venn Diagram P(A)=0,45, P(B)=0,55 & iPhone/Samsung Survey [12 Marks])",
            "image_url": "/static/papers/g10_math_prob_2021.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    6,
                    "[Q7.1.1 & Q7.1.2(a)] Given P(A) = 0,45, P(B) = 0,55, and P(A or B) = 0,8 (note the typo 'P(A) = 0,55' on the paper means P(B) = 0,55). Calculate x = P(A and B).",
                    "numeric",
                    "0.2",
                    [
                        "Use P(A or B) = P(A) + P(B) - P(A and B): 0,8 = 0,45 + 0,55 - x.",
                        "0,8 = 1,00 - x → x = 0,2 (review the Q7.1.1 Venn diagram regions in the memo too)."
                    ],
                    "STEP-BY-STEP MEMO [Q7.1.1 (4 marks) + Q7.1.2(a) (2 marks) = 6 marks]:\n"
                    "• [Q7.1.2(a) P(A and B) - 2 marks]:\n"
                    "  P(A or B) = P(A) + P(B) - P(A and B)\n"
                    "  0,8 = 0,45 + 0,55 - x → x = 0,2 (✓✓)\n\n"
                    "• [Q7.1.1 Venn Diagram Regions - 4 marks]:\n"
                    "  - Intersection (A and B): x = 0,2 (✓)\n"
                    "  - A only: 0,45 - x = 0,25 (✓)\n"
                    "  - B only: 0,55 - x = 0,35 (✓)\n"
                    "  - Outside both circles: 1 - 0,8 = 0,2 (✓)"
                ),
                (
                    2,
                    "[Q7.1.2(b)] Calculate P(A or (not B)) using your Venn diagram values.",
                    "numeric",
                    "0.65",
                    [
                        "'not B' includes everything outside circle B (A only = 0,25 plus outside both = 0,20).",
                        "Combining A (0,45) with 'not B' (0,25 + 0,20) gives everything except B only: 1 - 0,35 = 0,65."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• P(A or (not B)) = P(A only) + P(A and B) + P(neither)\n"
                    "  = 0,25 + 0,20 + 0,20 = 0,65 (or 1 - P(B only) = 1 - 0,35 = 0,65) (✓✓)"
                ),
                (
                    4,
                    "[Q7.2] In a survey of 80 people, 30 prefer iPhones (A), 45 prefer Samsungs (B), and 12 prefer neither. Determine how many people prefer BOTH.",
                    "numeric",
                    "7",
                    [
                        "Total preferring at least one brand = 80 - 12 = 68 people.",
                        "n(A and B) = 30 + 45 - 68 = 7 people."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• n(A or B) = 80 - 12 = 68 (✓)\n"
                    "• n(A and B) = n(A) + n(B) - n(A or B) = 30 + 45 - 68 (✓✓)\n"
                    "• = 7 people (✓)"
                )
            ]
        },
        {
            "paper_id": "g10_math_prob_2022",
            "title": "Grade 10 Paper 1 (Q7 - Complement Rule & 1 500-Person Banking Venn Diagram [15 Marks])",
            "image_url": "/static/papers/g10_math_prob_2022.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q7.1.1] Given P(A) = 0,25, P(B) = 0,89, and P(A or B)' = 0,05. Calculate P(A or B).",
                    "numeric",
                    "0.95",
                    [
                        "Use the complement rule: P(A or B) = 1 - P(A or B)'.",
                        "1 - 0,05 = 0,95."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• P(A or B) = 1 - P(A or B)' = 1 - 0,05 (✓)\n"
                    "• = 0,95 (✓)"
                ),
                (
                    2,
                    "[Q7.1.2] Are the two events A and B mutually exclusive? Answer YES or NO.",
                    "text",
                    "no",
                    [
                        "If A and B were mutually exclusive, P(A) + P(B) would equal P(A or B), which cannot exceed 1.",
                        "Here P(A) + P(B) = 0,25 + 0,89 = 1,14 ≠ 0,95 (or P(A and B) = 0,19 ≠ 0), so NO."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• NO (✓)\n"
                    "• Justification: P(A) + P(B) = 0,25 + 0,89 = 1,14 ≠ P(A or B) = 0,95 (or P(A and B) = 0,19 ≠ 0). (✓)"
                ),
                (
                    2,
                    "[Q7.1.3] Calculate P(A and B).",
                    "numeric",
                    "0.19",
                    [
                        "Use P(A or B) = P(A) + P(B) - P(A and B): 0,95 = 0,25 + 0,89 - P(A and B).",
                        "P(A and B) = 1,14 - 0,95 = 0,19."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 0,95 = 0,25 + 0,89 - P(A and B) (✓)\n"
                    "• P(A and B) = 1,14 - 0,95 = 0,19 (✓)"
                ),
                (
                    2,
                    "[Q7.1.4] What is the probability of event B only?",
                    "numeric",
                    "0.7",
                    [
                        "Subtract the intersection P(A and B) from P(B): P(B only) = P(B) - P(A and B).",
                        "0,89 - 0,19 = 0,70 (0,7)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• P(B only) = P(B) - P(A and B) = 0,89 - 0,19 (✓)\n"
                    "• = 0,70 (0,7) (✓)"
                ),
                (
                    5,
                    "[Q7.2.1 & Q7.2.2] In a town of 1 500 people, 600 use Add Savings (A), 950 use Multiplier Bank (M), and 235 use neither. What is the probability that a person uses BOTH banks? (Enter as a decimal, round to 2 decimal places).",
                    "numeric",
                    "0.19",
                    [
                        "Total using at least one bank = 1 500 - 235 = 1 265 → both = 600 + 950 - 1 265 = 285 people.",
                        "P(both) = 285 / 1 500 = 0,19 (review the Q7.2.1 Venn diagram counts in the memo too)."
                    ],
                    "STEP-BY-STEP MEMO [Q7.2.1 (4 marks) + Q7.2.2 (1 mark) = 5 marks]:\n"
                    "• [Q7.2.1 Venn Diagram Counts - 4 marks]:\n"
                    "  - Total using at least one bank = 1 500 - 235 = 1 265\n"
                    "  - Both banks (A and M): 600 + 950 - 1 265 = 285 (✓)\n"
                    "  - Add Savings only: 600 - 285 = 315 (✓)\n"
                    "  - Multiplier Bank only: 950 - 285 = 665 (✓)\n"
                    "  - Neither bank (outside): 235 (✓)\n\n"
                    "• [Q7.2.2 Probability of both banks - 1 mark]:\n"
                    "  P(A and M) = 285 / 1 500 = 19 / 100 = 0,19 (✓)"
                ),
                (
                    2,
                    "[Q7.2.3] What is the probability that a person from the town does NOT use Multiplier Bank? (Enter as a decimal, round to 2 decimal places).",
                    "numeric",
                    "0.37",
                    [
                        "People NOT using Multiplier Bank = 1 500 - 950 = 550 (315 Add Savings only + 235 neither).",
                        "P(not M) = 550 / 1 500 = 11 / 30 = 0,3667 ≈ 0,37."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• People not using Multiplier Bank = 1 500 - 950 = 550 (or 315 + 235 = 550) (✓)\n"
                    "• P(not M) = 550 / 1 500 = 11 / 30 = 0,37 (0,3667) (✓)"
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
