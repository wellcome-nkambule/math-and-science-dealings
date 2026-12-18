# past_papers_g11_math.py

EXAM_PAPERS_MATH_G11 = {
    "1. Exponents and Surds": [
        {
            "paper_id": "math_exp_2023",
            "title": "DBE Nov 2023 Paper 1 (Q1 - Exponents & Surds)",
            "image_url": "/static/papers/math_exp_nov2023_q1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2023 P1 Q1.1.1] Simplify without a calculator: (16^(-3/4)) × (8^(2/3)).",
                    "numeric",
                    "0.5",
                    [
                        "Rewrite 16 as 2⁴ and 8 as 2³.",
                        "16^(-3/4) = 2⁻³ = 1/8; 8^(2/3) = 2² = 4."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• (2⁴)^(-3/4) × (2³)^(2/3) (✓)\n"
                    "• = 2⁻³ × 2² = 2⁻¹ (✓)\n"
                    "• = 1/2 = 0,5 (✓)"
                ),
                (
                    4,
                    "[DBE Nov 2023 P1 Q1.2] Solve for x: √(x + 6) = x (enter only the valid solution).",
                    "numeric",
                    "3",
                    [
                        "Square both sides: x + 6 = x² -> x² - x - 6 = 0.",
                        "Factorise (x - 3)(x + 2) = 0 and test both roots in √(x + 6) = x."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• x + 6 = x² (✓)\n"
                    "• x² - x - 6 = 0 → (x - 3)(x + 2) = 0 (✓)\n"
                    "• x = 3 or x = -2 (✓)\n"
                    "• Check x = -2: √(-2 + 6) = 2 ≠ -2 (invalid). Therefore x = 3 only. (✓)"
                )
            ]
        },
        {
            "paper_id": "math_exp_2022",
            "title": "DBE Nov 2022 Paper 1 (Q1 - Surds & Exponential Equations)",
            "image_url": "/static/papers/math_exp_nov2022_q1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2022 P1 Q1.1] Simplify without a calculator: (√12 + √27) / √3.",
                    "numeric",
                    "5",
                    [
                        "Simplify √12 = 2√3 and √27 = 3√3.",
                        "(2√3 + 3√3) / √3 = 5√3 / √3."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• √12 = √(4×3) = 2√3 and √27 = √(9×3) = 3√3 (✓✓)\n"
                    "• (2√3 + 3√3) / √3 = 5√3 / √3 = 5 (✓)"
                ),
                (
                    4,
                    "[DBE Nov 2022 P1 Q1.2] Solve for x: 3^(x + 1) - 3^x = 54.",
                    "numeric",
                    "3",
                    [
                        "Factor out the common power 3^x: 3^x(3¹ - 1) = 54.",
                        "2 · 3^x = 54 -> 3^x = 27 = 3³."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 3^x · 3 - 3^x = 54 (✓)\n"
                    "• 3^x(3 - 1) = 54 → 2 · 3^x = 54 (✓)\n"
                    "• 3^x = 27 = 3³ (✓)\n"
                    "• x = 3 (✓)"
                )
            ]
        }
    ],

    "2. Equations and Inequalities": [
        {
            "paper_id": "math_eq_2023",
            "title": "DBE Nov 2023 Paper 1 (Q1 - Quadratics & Nature of Roots)",
            "image_url": "/static/papers/math_eq_nov2023_q1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2023 P1 Q1.1.2] Solve for x (correct to 2 decimal places): 3x² - 5x - 4 = 0. Enter the POSITIVE root.",
                    "numeric",
                    "2.26",
                    [
                        "Use the quadratic formula: x = [5 ± √((-5)² - 4(3)(-4))] / 6.",
                        "x = [5 ± √73] / 6."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• x = [-(-5) ± √((-5)² - 4(3)(-4))] / 2(3) (✓)\n"
                    "• x = (5 ± √73) / 6 (✓)\n"
                    "• x = 2,26 or x = -0,59 → Positive root = 2,26 (✓✓)"
                ),
                (
                    4,
                    "[DBE Nov 2023 P1 Q1.3] Given f(x) = x² - 4x + k, determine the maximum integer value of k for which f(x) = 0 has two UNEQUAL real roots.",
                    "numeric",
                    "3",
                    [
                        "For two unequal real roots, Δ = b² - 4ac > 0.",
                        "(-4)² - 4(1)(k) > 0 -> 16 - 4k > 0 -> k < 4."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• For unequal real roots: Δ > 0 (✓)\n"
                    "• (-4)² - 4(1)(k) > 0 → 16 - 4k > 0 (✓)\n"
                    "• k < 4 (✓)\n"
                    "• Largest integer value: k = 3 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_eq_2022",
            "title": "DBE Nov 2022 Paper 1 (Q1 - Quadratic Inequalities)",
            "image_url": "/static/papers/math_eq_nov2022_q1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2022 P1 Q1.3] Solve for x: x² - 2x - 8 ≤ 0. How many INTEGER values of x satisfy this inequality?",
                    "numeric",
                    "7",
                    [
                        "Factorise: (x - 4)(x + 2) ≤ 0 -> critical values x = -2 and x = 4.",
                        "The solution interval is -2 ≤ x ≤ 4 (integers: -2, -1, 0, 1, 2, 3, 4)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• (x - 4)(x + 2) ≤ 0 (✓)\n"
                    "• Critical values: x = -2 and x = 4 → -2 ≤ x ≤ 4 (✓✓)\n"
                    "• Integers in [-2 ; 4]: -2, -1, 0, 1, 2, 3, 4 → 7 integers (✓)"
                )
            ]
        }
    ],
    "3. Number Patterns": [
        {
            "paper_id": "math_pat_2023",
            "title": "DBE Nov 2023 Paper 1 (Q2 - Quadratic Sequence)",
            "image_url": "/static/papers/math_pat_nov2023_q2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2023 P1 Q2.1] Consider the quadratic pattern: 5 ; 12 ; 23 ; 38 ; ... Calculate the 15th term (T₁₅).",
                    "numeric",
                    "467",
                    [
                        "First differences: 7, 11, 15. Second difference: 2a = 4 -> a = 2.",
                        "3a + b = 7 -> b = 1; a + b + c = 5 -> c = 2. So Tn = 2n² + n + 2."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 2a = 4 → a = 2; 3(2) + b = 7 → b = 1; 2 + 1 + c = 5 → c = 2 (✓✓)\n"
                    "• Tn = 2n² + n + 2 (✓)\n"
                    "• T₁₅ = 2(15)² + 15 + 2 = 450 + 17 = 467 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_pat_2022",
            "title": "DBE Nov 2022 Paper 1 (Q2 - General Term & Finding n)",
            "image_url": "/static/papers/math_pat_nov2022_q2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2022 P1 Q2.2] A quadratic sequence has general term Tn = n² - 3n + 4. Which term of the sequence is equal to 112?",
                    "numeric",
                    "12",
                    [
                        "Set n² - 3n + 4 = 112 -> n² - 3n - 108 = 0.",
                        "Factorise (n - 12)(n + 9) = 0 (since n > 0)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• n² - 3n + 4 = 112 (✓)\n"
                    "• n² - 3n - 108 = 0 (✓)\n"
                    "• (n - 12)(n + 9) = 0 → n = 12 (n ≠ -9 since n ∈ ℕ) (✓✓)"
                )
            ]
        }
    ],

    "4. Functions and Graphs": [
        {
            "paper_id": "math_func_2023",
            "title": "DBE Nov 2023 Paper 1 (Q4 & Q5 - Parabola & Hyperbola)",
            "image_url": "/static/papers/math_func_nov2023_q4.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2023 P1 Q4.2] Given f(x) = -x² + 4x + 5, calculate the maximum value of f(x).",
                    "numeric",
                    "9",
                    [
                        "Axis of symmetry: x = -b / (2a) = -4 / 2(-1) = 2.",
                        "Substitute x = 2 into f(x): f(2) = -(2)² + 4(2) + 5."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Axis of symmetry: x = -b / (2a) = -4 / (-2) = 2 (✓✓)\n"
                    "• Maximum value: f(2) = -(2)² + 4(2) + 5 = -4 + 8 + 5 = 9 (✓✓)"
                ),
                (
                    3,
                    "[DBE Nov 2023 P1 Q5.1] Given g(x) = 6 / (x - 1) + 2, calculate the y-intercept of g.",
                    "numeric",
                    "-4",
                    [
                        "For the y-intercept, set x = 0.",
                        "g(0) = 6 / (0 - 1) + 2 = -6 + 2."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Set x = 0: y = 6 / (0 - 1) + 2 (✓)\n"
                    "• y = -6 + 2 = -4 → y-intercept is (0 ; -4) (✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_func_2022",
            "title": "DBE Nov 2022 Paper 1 (Q4 - Exponential Graph)",
            "image_url": "/static/papers/math_func_nov2022_q4.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2022 P1 Q4.1] The graph of h(x) = 2^(x - 1) - 4 intersects the x-axis at A. Calculate the x-coordinate of A.",
                    "numeric",
                    "3",
                    [
                        "Set h(x) = 0: 2^(x - 1) - 4 = 0 -> 2^(x - 1) = 4 = 2².",
                        "x - 1 = 2."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• 2^(x - 1) - 4 = 0 → 2^(x - 1) = 2² (✓✓)\n"
                    "• x - 1 = 2 → x = 3 (✓)"
                )
            ]
        }
    ],

    "5. Financial Mathematics": [
        {
            "paper_id": "math_fin_2023",
            "title": "DBE Nov 2023 Paper 1 (Q7 - Depreciation & Compounding)",
            "image_url": "/static/papers/math_fin_nov2023_q7.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2023 P1 Q7.1] A machine bought for R80 000 depreciates at 12% p.a. on a reducing-balance basis. Calculate its value after 4 years in Rands (round to 2 decimal places).",
                    "numeric",
                    "47975.63",
                    [
                        "Use A = P(1 - i)^n with P = 80 000, i = 0,12, n = 4.",
                        "80 000 × (0,88)⁴."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• A = P(1 - i)^n (✓)\n"
                    "• A = 80 000(1 - 0,12)⁴ = 80 000(0,88)⁴ (✓✓)\n"
                    "• A = R47 975,63 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_fin_2022",
            "title": "DBE Nov 2022 Paper 1 (Q7 - Effective Interest Rate)",
            "image_url": "/static/papers/math_fin_nov2022_q7.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2022 P1 Q7.1] Calculate the effective annual interest rate (in %, round to 2 decimal places) equivalent to a nominal rate of 10,5% p.a. compounded semi-annually.",
                    "numeric",
                    "10.78",
                    [
                        "Use 1 + i_eff = (1 + 0,105 / 2)².",
                        "(1,0525)² - 1, then multiply by 100."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 1 + i_eff = (1 + 0,105/2)² (✓✓)\n"
                    "• 1 + i_eff = (1,0525)² = 1,107756 (✓)\n"
                    "• i_eff = 10,78% (✓)"
                )
            ]
        }
    ],
    "6. Probability": [
        {
            "paper_id": "math_prob_2023",
            "title": "DBE Nov 2023 Paper 1 (Q8 - Venn Diagrams)",
            "image_url": "/static/papers/math_prob_nov2023_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2023 P1 Q8.1] In a class of 40 learners, 24 take Physical Sciences, 18 take Geography, and 8 take both. Calculate the probability that a randomly chosen learner takes NEITHER subject (as a decimal).",
                    "numeric",
                    "0.15",
                    [
                        "Use a Venn diagram: Science only = 24 - 8 = 16; Geography only = 18 - 8 = 10; Both = 8.",
                        "Total taking at least one = 16 + 8 + 10 = 34 -> Neither = 40 - 34 = 6 -> P = 6 / 40."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• n(S or G) = 24 + 18 - 8 = 34 (✓✓)\n"
                    "• n(neither) = 40 - 34 = 6 (✓)\n"
                    "• P(neither) = 6 / 40 = 0,15 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_prob_2022",
            "title": "DBE Nov 2022 Paper 1 (Q8 - Tree Diagrams)",
            "image_url": "/static/papers/math_prob_nov2022_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2022 P1 Q8.2] A bag contains 5 red and 3 blue marbles. Two marbles are drawn WITHOUT replacement. Calculate the probability that both marbles are red (round to 2 decimal places).",
                    "numeric",
                    "0.36",
                    [
                        "First draw: P(R₁) = 5/8. Second draw without replacement: P(R₂) = 4/7.",
                        "Multiply: (5/8) × (4/7) = 20/56 = 5/14."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• P(R and R) = (5/8) × (4/7) (✓✓)\n"
                    "• = 20/56 = 5/14 = 0,36 (✓✓)"
                )
            ]
        }
    ],

    "7. Analytical Geometry": [
        {
            "paper_id": "math_ana_2023",
            "title": "DBE Nov 2023 Paper 2 (Q3 - Gradient, Distance & Inclination)",
            "image_url": "/static/papers/math_ana_nov2023_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2023 P2 Q3.1] Given A(-3 ; 2) and B(5 ; -4), calculate the length of AB.",
                    "numeric",
                    "10",
                    [
                        "Use d = √[(x₂ - x₁)² + (y₂ - y₁)²].",
                        "d = √[(5 - (-3))² + (-4 - 2)²] = √(8² + (-6)²)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• d = √[(5 + 3)² + (-4 - 2)²] (✓)\n"
                    "• = √(64 + 36) = √100 = 10 units (✓✓)"
                ),
                (
                    3,
                    "[DBE Nov 2023 P2 Q3.2] Calculate the angle of inclination θ (in degrees, round to 2 decimal places) of line AB with gradient m = -3/4.",
                    "numeric",
                    "143.13",
                    [
                        "Use tan(θ) = -3/4 = -0,75.",
                        "Reference angle = tan⁻¹(0,75) = 36,87° -> θ = 180° - 36,87°."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• tan(θ) = -3/4 (✓)\n"
                    "• Reference angle = 36,87° → θ = 180° - 36,87° = 143,13° (✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_ana_2022",
            "title": "DBE Nov 2022 Paper 2 (Q3 - Perpendicular Lines & Equation)",
            "image_url": "/static/papers/math_ana_nov2022_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2022 P2 Q3.3] Line PQ has gradient 2. Line QR is perpendicular to PQ and passes through Q(4 ; 1). Calculate the y-intercept c of line QR.",
                    "numeric",
                    "3",
                    [
                        "Perpendicular gradient: m_QR = -1/2 = -0,5.",
                        "Substitute Q(4 ; 1) into y = -0,5x + c: 1 = -0,5(4) + c."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• m_QR = -1/2 (since m_PQ × m_QR = -1) (✓✓)\n"
                    "• 1 = (-1/2)(4) + c → 1 = -2 + c → c = 3 (✓✓)"
                )
            ]
        }
    ],

    "8. Trigonometry": [
        {
            "paper_id": "math_trig_2023",
            "title": "DBE Nov 2023 Paper 2 (Q5 & Q6 - Reduction & 2D Sine/Cosine Rule)",
            "image_url": "/static/papers/math_trig_nov2023_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2023 P2 Q5.2] Simplify without a calculator: sin(150°) · cos(300°) + cos(240°) · sin(330°).",
                    "numeric",
                    "0.5",
                    [
                        "sin(150°) = 0,5; cos(300°) = 0,5; cos(240°) = -0,5; sin(330°) = -0,5.",
                        "(0,5)(0,5) + (-0,5)(-0,5) = 0,25 + 0,25."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• sin(30°)·cos(60°) + (-cos 60°)(-sin 30°) (✓✓)\n"
                    "• = (0,5)(0,5) + (-0,5)(-0,5) = 0,25 + 0,25 = 0,5 (✓✓)"
                ),
                (
                    4,
                    "[DBE Nov 2023 P2 Q6.2] In ΔPQR, PQ = 7 cm, PR = 9 cm, and angle P = 60°. Calculate the length of QR in cm (round to 2 decimal places).",
                    "numeric",
                    "8.19",
                    [
                        "Use the Cosine Rule: QR² = PQ² + PR² - 2(PQ)(PR)·cos(P).",
                        "QR² = 7² + 9² - 2(7)(9)·cos(60°) = 49 + 81 - 63 = 67."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• QR² = 7² + 9² - 2(7)(9)cos(60°) (✓✓)\n"
                    "• QR² = 49 + 81 - 63 = 67 (✓)\n"
                    "• QR = √67 = 8,19 cm (✓)"
                )
            ]
        },
        {
            "paper_id": "math_trig_2022",
            "title": "DBE Nov 2022 Paper 2 (Q5 - General Solution)",
            "image_url": "/static/papers/math_trig_nov2022_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[DBE Nov 2022 P2 Q5.3] Solve for x ∈ [0° ; 360°]: 2·cos(x) + √3 = 0. Enter the SMALLEST positive angle in degrees.",
                    "numeric",
                    "150",
                    [
                        "Isolate cos(x): cos(x) = -√3 / 2 (negative in Quadrants II and III).",
                        "Reference angle = cos⁻¹(√3 / 2) = 30° -> Quadrant II: x = 180° - 30°."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• cos(x) = -√3 / 2 (✓)\n"
                    "• Reference angle = 30° (✓)\n"
                    "• Quadrant II: x = 180° - 30° = 150° (Quadrant III: 210°) → Smallest = 150° (✓✓)"
                )
            ]
        }
    ],
    "9. Euclidean Geometry & Measurement": [
        {
            "paper_id": "math_euc_2023",
            "title": "DBE Nov 2023 Paper 2 (Q8 & Q9 - Circle Theorems & Tangents)",
            "image_url": "/static/papers/math_euc_nov2023_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2023 P2 Q8.1] O is the centre of a circle with radius 13 cm. Chord AB has length 24 cm and M is the midpoint of AB. Calculate the length of OM in cm.",
                    "numeric",
                    "5",
                    [
                        "Line from centre to midpoint of chord is perpendicular to the chord (OM ⊥ AB), and AM = 24 / 2 = 12 cm.",
                        "Use Pythagoras in ΔOMA: OM² = OA² - AM² = 13² - 12²."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• AM = 12 cm and ∠OMA = 90° (line from centre to midpt of chord) (✓)\n"
                    "• OM² = 13² - 12² = 169 - 144 = 25 (✓)\n"
                    "• OM = 5 cm (✓)"
                ),
                (
                    3,
                    "[DBE Nov 2023 P2 Q9.2] PA and PB are tangents from external point P to a circle. If angle APB = 52°, calculate angle PAB in degrees.",
                    "numeric",
                    "64",
                    [
                        "Tangents from the same external point are equal (PA = PB), so ΔPAB is isosceles.",
                        "∠PAB = (180° - 52°) / 2."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• PA = PB (tangents from same point) → ∠PAB = ∠PBA (✓)\n"
                    "• ∠PAB = (180° - 52°) / 2 = 128° / 2 = 64° (✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_euc_2022",
            "title": "DBE Nov 2022 Paper 2 (Q8 - Cyclic Quadrilaterals)",
            "image_url": "/static/papers/math_euc_nov2022_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2022 P2 Q8.2] PQRS is a cyclic quadrilateral. Side QR is extended to T. If exterior angle SRT = 108°, calculate interior opposite angle QPS in degrees.",
                    "numeric",
                    "108",
                    [
                        "Apply the Exterior Angle of a Cyclic Quadrilateral theorem.",
                        "Exterior angle of a cyclic quad equals the interior opposite angle."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• ∠QPS = ∠SRT = 108° (ext. ∠ of cyclic quad = int. opp. ∠) (✓✓✓)"
                )
            ]
        }
    ],

    "10. Statistics": [
        {
            "paper_id": "math_stat_2023",
            "title": "DBE Nov 2023 Paper 2 (Q1 & Q2 - Mean & Ogive)",
            "image_url": "/static/papers/math_stat_nov2023_q1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2023 P2 Q1.1] The test marks of 6 learners are: 42 ; 48 ; 54 ; 60 ; 66 ; 90. Calculate the mean mark.",
                    "numeric",
                    "60",
                    [
                        "Add all 6 values and divide by 6.",
                        "(42 + 48 + 54 + 60 + 66 + 90) / 6 = 360 / 6."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Mean = (42 + 48 + 54 + 60 + 66 + 90) / 6 (✓)\n"
                    "• = 360 / 6 = 60 (✓✓)"
                ),
                (
                    3,
                    "[DBE Nov 2023 P2 Q2.2] From a cumulative frequency curve (ogive) of 80 learners, at which learner position is the upper quartile (Q3) read?",
                    "numeric",
                    "60",
                    [
                        "Q3 corresponds to 75% (3/4) of the total frequency n = 80.",
                        "0,75 × 80."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Position of Q3 = (3/4) × 80 = 60th learner (✓✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_stat_2022",
            "title": "DBE Nov 2022 Paper 2 (Q1 - Box-and-Whisker & IQR)",
            "image_url": "/static/papers/math_stat_nov2022_q1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[DBE Nov 2022 P2 Q1.3] A box-and-whisker plot has Min = 18, Q1 = 32, Median = 45, Q3 = 71, Max = 94. Calculate the Interquartile Range (IQR).",
                    "numeric",
                    "39",
                    [
                        "IQR = Q3 - Q1.",
                        "71 - 32."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• IQR = Q3 - Q1 (✓)\n"
                    "• = 71 - 32 = 39 (✓✓)"
                )
            ]
        }
    ]
}

PAST_PAPERS_MATH_G11 = {
    topic_name: [q for paper in papers for q in paper["questions"]]
    for topic_name, papers in EXAM_PAPERS_MATH_G11.items()
}
