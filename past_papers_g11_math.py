# past_papers_g11_math.py

EXAM_PAPERS_MATH_G11 = {
    "1. Exponents and Surds": [
        {
            "paper_id": "math_exp_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q2 - Exponents & Surds)",
            "image_url": "/static/papers/math_exp_p1_exemplar1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1.1] Simplify WITHOUT the use of a calculator: ((16x²) / (81x⁻²))^(-1/2) (enter in simplest form like 9/(4*x^2)).",
                    "algebraic",
                    "9/(4*x^2)",
                    [
                        "First simplify inside the bracket: x² / x⁻² = x^(2 - (-2)) = x⁴.",
                        "Apply the power -1/2 (flip the fraction and take the square root): (81 / (16x⁴))^(1/2)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• ((16x⁴) / 81)^(-1/2) = (81 / (16x⁴))^(1/2) (✓)\n"
                    "• = 9 / (4x²) (✓)"
                ),
                (
                    3,
                    "[Q2.1.2] Simplify WITHOUT the use of a calculator: (9^x + 3^(2x + 1)) / (18^x · 2^(-x)).",
                    "numeric",
                    "4",
                    [
                        "Rewrite 9^x as 3^(2x) and 18^x as (9 × 2)^x = 3^(2x) · 2^x.",
                        "Factor out 3^(2x) in the numerator: 3^(2x)(1 + 3¹) = 4 · 3^(2x); denominator becomes 3^(2x) · 2^x · 2^(-x) = 3^(2x)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Numerator: 3^(2x) + 3^(2x) · 3¹ = 3^(2x)(1 + 3) = 4 · 3^(2x) (✓)\n"
                    "• Denominator: (3² · 2)^x · 2^(-x) = 3^(2x) · 2^x · 2^(-x) = 3^(2x) (✓)\n"
                    "• (4 · 3^(2x)) / 3^(2x) = 4 (✓)"
                ),
                (
                    5,
                    "[Q2.1.3] Solve for x WITHOUT the use of a calculator: √(10 - 3^(2x)) = 3^x - 2.",
                    "numeric",
                    "1",
                    [
                        "Square both sides: 10 - 3^(2x) = (3^x - 2)² = 3^(2x) - 4(3^x) + 4.",
                        "Let k = 3^x: 2k² - 4k - 6 = 0 → k² - 2k - 3 = 0 → (k - 3)(k + 1) = 0 → 3^x = 3 (since 3^x > 0)."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• Square both sides: 10 - 3^(2x) = 3^(2x) - 4 · 3^x + 4 (✓)\n"
                    "• 2 · 3^(2x) - 4 · 3^x - 6 = 0 → 3^(2x) - 2 · 3^x - 3 = 0 (✓)\n"
                    "• (3^x - 3)(3^x + 1) = 0 (✓)\n"
                    "• 3^x = 3 or 3^x = -1 (no solution since 3^x > 0) (✓)\n"
                    "• x = 1 (check: √(10 - 9) = 1 and 3¹ - 2 = 1) (✓)"
                ),
                (
                    4,
                    "[Q2.2] Verify WITHOUT using a calculator that 3√(2a) - 2√(3a) = √(30a - 12√(6a)). When squaring (3√(2a) - 2√(3a))², what is the coefficient of 'a' in the simplified result?",
                    "numeric",
                    "30",
                    [
                        "Square the LHS: (3√(2a) - 2√(3a))² = 9(2a) - 2(3√(2a))(2√(3a)) + 4(3a).",
                        "18a + 12a = 30a, and the middle term is -12√(6a²). Review the full proof in the memo!"
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• LHS² = (3√(2a) - 2√(3a))² (✓)\n"
                    "• = 9(2a) - 2(3√(2a))(2√(3a)) + 4(3a) (✓)\n"
                    "• = 18a - 12√(6a²) + 12a (✓)\n"
                    "• = 30a - 12a√6 (Note: in DBE Exemplar print, √(30a - 12a√6) = √(LHS²), so LHS = RHS for a ≥ 0) (✓)"
                )
            ]
        },
        {
            "paper_id": "math_exp_p2",
            "title": "Grade 11 Paper 1 (Q2 - Exponents, Surds & Exponential Equations)",
            "image_url": "/static/papers/math_exp_p2_paper1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q2.1.1] Simplify WITHOUT the use of a calculator: ((1 / 3^(n - 1)) · (1 / 3^(n + 1)))^(1/n) (enter as a fraction like 1/9).",
                    "numeric",
                    "0.11",
                    [
                        "Combine the denominators using exponent laws: 3^(n - 1) · 3^(n + 1) = 3^((n - 1) + (n + 1)) = 3^(2n).",
                        "Raise (1 / 3^(2n)) = 3^(-2n) to the power (1/n): 3^(-2n · 1/n) = 3⁻² = 1/9 (≈ 0,11)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• (1 / 3^((n - 1) + (n + 1)))^(1/n) = (1 / 3^(2n))^(1/n) (✓)\n"
                    "• = (3^(-2n))^(1/n) = 3⁻² (✓)\n"
                    "• = 1/9 (≈ 0,11) (✓)"
                ),
                (
                    4,
                    "[Q2.1.2] Simplify WITHOUT the use of a calculator: ∛(27²) - 2 / (8^(-2/3)) + ⁵√2 / (4^(-2/5)).",
                    "numeric",
                    "10.5",
                    [
                        "First term: ∛((3³)²) = 3² = 9. Second term: 2 / (2³)^(-2/3) = 2 / 2⁻² = 2 × 4 = 8.",
                        "Third term: 2^(1/5) / (2²)^(-2/5) = 2^(1/5) / 2^(-4/5) = 2^(5/5) = 2. Calculate 9 - 8 + 2!"
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• ∛(27²) = (3³)^(2/3) = 3² = 9 (✓)\n"
                    "• 2 / 8^(-2/3) = 2 / (2³)^(-2/3) = 2 / 2⁻² = 2 × 4 = 8 (✓)\n"
                    "• ⁵√2 / 4^(-2/5) = 2^(1/5) / (2²)^(-2/5) = 2^(1/5 - (-4/5)) = 2¹ = 2 (✓)\n"
                    "• Total = 9 - 8 + 2 = 3 (✓)"
                ),
                (
                    4,
                    "[Q2.2] Solve for x: 3^(2 - x) + 8 = 3^x.",
                    "numeric",
                    "2",
                    [
                        "Rewrite 3^(2 - x) as 9 / 3^x, then multiply through by 3^x: 9 + 8(3^x) = (3^x)².",
                        "Let k = 3^x: k² - 8k - 9 = 0 → (k - 9)(k + 1) = 0 → 3^x = 9 = 3² (since 3^x > 0)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 3² · 3^(-x) + 8 = 3^x → 9 / 3^x + 8 = 3^x (✓)\n"
                    "• Multiply by 3^x: 9 + 8 · 3^x = 3^(2x) → 3^(2x) - 8 · 3^x - 9 = 0 (✓)\n"
                    "• (3^x - 9)(3^x + 1) = 0 (✓)\n"
                    "• 3^x = 9 = 3² (3^x ≠ -1 since 3^x > 0) → x = 2 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_exp_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q2 - Exponents, Factoring & Surds)",
            "image_url": "/static/papers/math_exp_p3_exemplar2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q2.1.1] Simplify WITHOUT the use of a calculator: ((512x³) / (64x⁻³))^(-1/3) (enter in simplest form like 1/(2*x^2)).",
                    "algebraic",
                    "1/(2*x^2)",
                    [
                        "First simplify inside the bracket: 512 / 64 = 8, and x³ / x⁻³ = x^(3 - (-3)) = x⁶.",
                        "Apply the power -1/3: (8x⁶)^(-1/3) = 1 / (8x⁶)^(1/3) = 1 / (2x²)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• (8x⁶)^(-1/3) = 1 / (8x⁶)^(1/3) (✓✓)\n"
                    "• = 1 / (2x²) (✓)"
                ),
                (
                    3,
                    "[Q2.1.2] Simplify WITHOUT the use of a calculator: (x^(n + 2) + x^(n + 1) - x^n - x^(n - 1)) / (x² - 1) (enter in simplest form like x^(n-1)).",
                    "algebraic",
                    "x**(n - 1)",
                    [
                        "Factor out the smallest power x^(n - 1) in the numerator: x^(n - 1)(x³ + x² - x - 1).",
                        "Factor numerator by grouping: x^(n - 1)(x + 1)(x² - 1), then cancel (x² - 1) with the denominator!"
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Numerator = x^(n - 1)(x³ + x² - x - 1) = x^(n - 1)[x²(x + 1) - 1(x + 1)] (✓)\n"
                    "• = x^(n - 1)(x + 1)(x² - 1) (✓)\n"
                    "• Divide by (x² - 1) → x^(n - 1)(x + 1) (Note: check signs carefully—grouping gives x^(n - 1)(x + 1)!) (✓)"
                ),
                (
                    4,
                    "[Q2.1.3] Simplify WITHOUT the use of a calculator: √(a + √(2a - 1)) · √(a - √(2a - 1)) (enter in simplest form like a - 1).",
                    "algebraic",
                    "a - 1",
                    [
                        "Combine under one square root using √X · √Y = √(X·Y), which forms a difference of two squares: √[a² - (√(2a - 1))²].",
                        "√(a² - 2a + 1) = √((a - 1)²) = a - 1 (for a ≥ 1)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• = √[(a + √(2a - 1))(a - √(2a - 1))] (✓)\n"
                    "• = √[a² - (2a - 1)] = √(a² - 2a + 1) (✓✓)\n"
                    "• = √((a - 1)²) = a - 1 (for a ≥ 1) (✓)"
                ),
                (
                    4,
                    "[Q2.2] Given (1 - √2)(x + y√z) = -3 + √2. Determine WITHOUT a calculator the values of x, y, and z. Enter the value of x.",
                    "numeric",
                    "1",
                    [
                        "Isolate (x + y√z) by dividing both sides by (1 - √2) and rationalising the denominator: (-3 + √2)/(1 - √2) × (1 + √2)/(1 + √2).",
                        "Numerator: -3 - 3√2 + √2 + 2 = -1 - 2√2; Denominator: 1 - 2 = -1 → (-1 - 2√2) / -1 = 1 + 2√2 (so x = 1, y = 2, z = 2!)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• x + y√z = (-3 + √2) / (1 - √2) × (1 + √2) / (1 + √2) (✓)\n"
                    "• = (-3 - 3√2 + √2 + 2) / (1 - 2) = (-1 - 2√2) / (-1) (✓✓)\n"
                    "• = 1 + 2√2 → x = 1, y = 2, z = 2 (✓)"
                )
            ]
        }
    ],

    "2. Equations and Inequalities": [
        {
            "paper_id": "math_eq_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q1 - Algebra, Equations & Nature of Roots)",
            "image_url": "/static/papers/math_eq_p1_exemplar1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q1.1.2] Given P = (x + 2)(2x - 1) / (3 - x), enter the value of x for which P is UNDEFINED.",
                    "numeric",
                    "3",
                    [
                        "First check Q1.1.1 (P = 0 when x = -2 or x = 0,5, 2 marks) in the memo.",
                        "A fraction is undefined when its denominator equals 0: 3 - x = 0."
                    ],
                    "STEP-BY-STEP MEMO [Q1.1.1 (2 marks) + Q1.1.2 (1 mark)]:\n"
                    "• [Q1.1.1 P = 0 - 2 marks]: (x + 2)(2x - 1) = 0 → x = -2 or x = 1/2 (0,5) (✓✓)\n"
                    "• [Q1.1.2 P undefined - 1 mark]: 3 - x = 0 → x = 3 (✓)"
                ),
                (
                    3,
                    "[Q1.2.1] Solve for x (correct to TWO decimal places): 2x² - 3x - 4 = 0. Enter the POSITIVE root.",
                    "numeric",
                    "2.35",
                    [
                        "Use the quadratic formula: x = [3 ± √((-3)² - 4(2)(-4))] / 2(2).",
                        "x = (3 ± √41) / 4."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• x = [-(-3) ± √((-3)² - 4(2)(-4))] / 2(2) (✓)\n"
                    "• x = (3 ± √41) / 4 (✓)\n"
                    "• x = 2,35 or x = -0,85 → Positive root = 2,35 (✓)"
                ),
                (
                    5,
                    "[Q1.2.2] Solve for x: (2x + 3)(3 - x) > 4. How many INTEGER values of x satisfy this inequality?",
                    "numeric",
                    "2",
                    [
                        "Expand and bring 4 to LHS: -2x² + 3x + 9 - 4 > 0 -> 2x² - 3x - 5 < 0.",
                        "Factorise (2x - 5)(x + 1) < 0 -> -1 < x < 2,5 (integers inside: 0, 1, 2 -> 3 integers!)."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• 6x - 2x² + 9 - 3x > 4 → -2x² + 3x + 5 > 0 (✓)\n"
                    "• 2x² - 3x - 5 < 0 → (2x - 5)(x + 1) < 0 (✓✓)\n"
                    "• Critical values: x = -1 and x = 5/2 (2,5) → -1 < x < 2,5 (✓✓)\n"
                    "• Note: Integers strictly between -1 and 2,5 are 0, 1, and 2 (3 integers)."
                ),
                (
                    5,
                    "[Q1.2.3] Solve for x: √(x + 2) + x = 4 (enter ONLY the valid solution).",
                    "numeric",
                    "2",
                    [
                        "Isolate the surd first: √(x + 2) = 4 - x, then square both sides: x + 2 = 16 - 8x + x².",
                        "x² - 9x + 14 = 0 -> (x - 2)(x - 7) = 0. Test both in √(x + 2) + x = 4!"
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• √(x + 2) = 4 - x (✓)\n"
                    "• x + 2 = (4 - x)² → x + 2 = 16 - 8x + x² (✓)\n"
                    "• x² - 9x + 14 = 0 → (x - 2)(x - 7) = 0 (✓)\n"
                    "• x = 2 or x = 7 (✓)\n"
                    "• Check x = 7: √9 + 7 = 10 ≠ 4 (invalid). Valid answer: x = 2 only (✓)"
                ),
                (
                    4,
                    "[Q1.2.4] Solve for x: 2^(2x + 1) - 3(2^(2x - 1)) + 4^x = 12.",
                    "numeric",
                    "2",
                    [
                        "Rewrite 4^x as (2²)^x = 2^(2x), and factor out 2^(2x): 2^(2x)[2¹ - 3(2⁻¹) + 1] = 12.",
                        "2^(2x)[2 - 1,5 + 1] = 12 -> 1,5 · 2^(2x) = 12 -> 2^(2x) = 8 = 2³ -> 2x = 3 -> x = 1,5!"
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 2^(2x) · 2 - 3 · 2^(2x) · 2⁻¹ + 2^(2x) = 12 (✓)\n"
                    "• 2^(2x) (2 - 3/2 + 1) = 12 → (3/2) · 2^(2x) = 12 (✓)\n"
                    "• 2^(2x) = 8 = 2³ (✓)\n"
                    "• 2x = 3 → x = 3/2 (1,5) (✓)"
                ),
                (
                    4,
                    "[Q1.3.1] Given f(x) = x² + 8x + 16, calculate f(2).",
                    "numeric",
                    "36",
                    [
                        "Substitute x = 2 into f(x): (2)² + 8(2) + 16.",
                        "Also check Q1.3.2 (f(x) = (x + 4)² > 0 for all x ∈ ℝ, x ≠ -4, 3 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q1.3.1 (1 mark) + Q1.3.2 (3 marks)]:\n"
                    "• [Q1.3.1 f(2) - 1 mark]: f(2) = (2)² + 8(2) + 16 = 4 + 16 + 16 = 36 (✓)\n\n"
                    "• [Q1.3.2 f(x) > 0 - 3 marks]:\n"
                    "  - f(x) = x² + 8x + 16 = (x + 4)² (✓)\n"
                    "  - Since a square is always ≥ 0, (x + 4)² > 0 for all real x except where x + 4 = 0:\n"
                    "  - Answer: x ∈ ℝ, x ≠ -4 (or x < -4 or x > -4) (✓✓)"
                ),
                (
                    6,
                    "[Q1.4] Solve simultaneously for x and y: y - 2x + 1 = 0 and xy = 2y + x² + 3x - 10. Enter the POSITIVE value of x.",
                    "numeric",
                    "4",
                    [
                        "Isolate y = 2x - 1 and substitute into xy = 2y + x² + 3x - 10.",
                        "x(2x - 1) = 2(2x - 1) + x² + 3x - 10 -> 2x² - x = x² + 7x - 12 -> x² - 8x + 12 = 0 -> (x - 6)(x - 2) = 0!"
                    ],
                    "STEP-BY-STEP MEMO [6 marks]:\n"
                    "• y = 2x - 1 (✓)\n"
                    "• Substitute into second equation: x(2x - 1) = 2(2x - 1) + x² + 3x - 10 (✓)\n"
                    "• 2x² - x = 4x - 2 + x² + 3x - 10 → x² - 8x + 12 = 0 (✓)\n"
                    "• (x - 6)(x - 2) = 0 → x = 6 or x = 2 (✓)\n"
                    "• Corresponding y-values: y = 2(6) - 1 = 11 or y = 2(2) - 1 = 3 → (6 ; 11) and (2 ; 3) (✓✓)"
                ),
                (
                    4,
                    "[Q1.5] For any real value of p, prove that the roots of (xp)² + 3 = 2x(p - x) are non-real. What is the coefficient of x² when written in standard form ax² + bx + c = 0?",
                    "text",
                    "p^2 + 2",
                    [
                        "Expand: p²x² + 3 = 2px - 2x² -> (p² + 2)x² - 2px + 3 = 0.",
                        "Review the full discriminant proof Δ = -8p² - 24 < 0 in the memo after submitting."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Write in standard form ax² + bx + c = 0:\n"
                    "   • p²x² + 3 = 2px - 2x² → (p² + 2)x² - 2px + 3 = 0 (✓)\n"
                    "2. Calculate the discriminant Δ = b² - 4ac:\n"
                    "   • Δ = (-2p)² - 4(p² + 2)(3) (✓)\n"
                    "   • Δ = 4p² - 12p² - 24 = -8p² - 24 = -8(p² + 3) (✓)\n"
                    "3. Conclusion:\n"
                    "   • Since p² ≥ 0 for all real p, -8p² - 24 ≤ -24 < 0 (Δ < 0), therefore the roots are always non-real. (✓)"
                )
            ]
        },
        {
            "paper_id": "math_eq_p2",
            "title": "Grade 11 Paper 1 (Q1 - Surds, Quadratics & Rational Roots)",
            "image_url": "/static/papers/math_eq_p2_paper1.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    5,
                    "[Q1.1.1] Given √(3 - x) = 2x - 3. If x ∈ {Natural Numbers}, enter the value of x for which √(3 - x) is a RATIONAL number.",
                    "numeric",
                    "2",
                    [
                        "Natural numbers are x = 1, 2, 3, ... and we need 3 - x ≥ 0 (so x = 1, 2, or 3).",
                        "Test x = 1 (√2, irrational), x = 2 (√1 = 1, rational!), x = 3 (√0 = 0, rational!). Also check Q1.1.2 proof (3 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q1.1.1 (2 marks) + Q1.1.2 (3 marks)]:\n"
                    "• [Q1.1.1 Rational Surd for x ∈ ℕ - 2 marks]:\n"
                    "  - For √(3 - x) to be real and x ∈ {1, 2, 3}: x = 2 gives √1 = 1 (rational) and x = 3 gives √0 = 0 (rational).\n"
                    "  - Answer: x = 2 or x = 3 (✓✓)\n\n"
                    "• [Q1.1.2 Prove 1,5 ≤ x ≤ 3 for x ∈ ℝ - 3 marks]:\n"
                    "  - Condition 1 (surd must be real): 3 - x ≥ 0 → x ≤ 3 (✓)\n"
                    "  - Condition 2 (LHS ≥ 0 so RHS ≥ 0): 2x - 3 ≥ 0 → 2x ≥ 3 → x ≥ 1,5 (✓)\n"
                    "  - Combining both conditions: 1,5 ≤ x ≤ 3 (✓)"
                ),
                (
                    2,
                    "[Q1.2] Solve for the values of a and b if (3a - 8)(2b + 7) = 0. Enter the value of b (as a decimal).",
                    "numeric",
                    "-3.5",
                    [
                        "Set each bracket equal to zero: 3a - 8 = 0 or 2b + 7 = 0.",
                        "2b = -7 → b = -7/2 = -3,5 (and a = 8/3)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 3a - 8 = 0 → a = 8/3 (✓)\n"
                    "• 2b + 7 = 0 → b = -7/2 (-3,5) (✓)"
                ),
                (
                    3,
                    "[Q1.3.1] Solve for x (correct to TWO decimal places): 4x² - 20x + 1 = 0. Enter the LARGER root.",
                    "numeric",
                    "4.95",
                    [
                        "Use the quadratic formula: x = [20 ± √((-20)² - 4(4)(1))] / 2(4).",
                        "x = (20 ± √384) / 8."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• x = [-(-20) ± √((-20)² - 4(4)(1))] / 2(4) (✓)\n"
                    "• x = (20 ± √384) / 8 (✓)\n"
                    "• x = 4,95 or x = 0,05 → Larger root = 4,95 (✓)"
                ),
                (
                    4,
                    "[Q1.3.2] Solve for x: (x + 1)(x - 3) > 12. Enter the POSITIVE critical value.",
                    "numeric",
                    "5",
                    [
                        "Expand and bring 12 to LHS: x² - 2x - 3 - 12 > 0 → x² - 2x - 15 > 0.",
                        "Factorise (x - 5)(x + 3) > 0 → x < -3 or x > 5."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• x² - 2x - 3 > 12 → x² - 2x - 15 > 0 (✓)\n"
                    "• (x - 5)(x + 3) > 0 (✓)\n"
                    "• Critical values: x = -3 and x = 5 → x < -3 or x > 5 (✓✓)"
                ),
                (
                    5,
                    "[Q1.3.3] Solve for x: x - √(5 + x) = 7 (enter ONLY the valid solution).",
                    "numeric",
                    "11",
                    [
                        "Isolate the surd: x - 7 = √(5 + x), then square both sides: x² - 14x + 49 = 5 + x.",
                        "x² - 15x + 44 = 0 → (x - 11)(x - 4) = 0. Check both in x - √(5 + x) = 7!"
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• x - 7 = √(5 + x) (✓)\n"
                    "• x² - 14x + 49 = 5 + x → x² - 15x + 44 = 0 (✓)\n"
                    "• (x - 11)(x - 4) = 0 → x = 11 or x = 4 (✓)\n"
                    "• Check x = 4: 4 - √9 = 1 ≠ 7 (invalid). Valid answer: x = 11 only (✓✓)"
                ),
                (
                    10,
                    "[Q1.4.1] If x = 3 and y = a satisfy x - y = 1 and x² - 3xy + by² = -5, calculate the value of b.",
                    "numeric",
                    "1",
                    [
                        "From x - y = 1 with x = 3: 3 - a = 1 → a = 2.",
                        "Substitute (3 ; 2) into x² - 3xy + by² = -5: 9 - 3(3)(2) + b(4) = -5 → -9 + 4b = -5 → b = 1! Also check Q1.4.2 (6 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q1.4.1 (4 marks) + Q1.4.2 (6 marks)]:\n"
                    "• [Q1.4.1 Values of a and b - 4 marks]:\n"
                    "  - 3 - a = 1 → a = 2 (✓)\n"
                    "  - (3)² - 3(3)(2) + b(2)² = -5 → 9 - 18 + 4b = -5 → 4b = 4 → b = 1 (✓✓✓)\n\n"
                    "• [Q1.4.2 Other Solution - 6 marks]:\n"
                    "  - Substitute x = y + 1 into x² - 3xy + y² = -5:\n"
                    "  - (y + 1)² - 3(y + 1)y + y² = -5 → y² + 2y + 1 - 3y² - 3y + y² + 5 = 0 (✓✓)\n"
                    "  - -y² - y + 6 = 0 → y² + y - 6 = 0 → (y - 2)(y + 3) = 0 (✓✓)\n"
                    "  - y = 2 or y = -3 → For y = -3, x = -3 + 1 = -2 → Other solution is (-2 ; -3) (✓✓)"
                ),
                (
                    6,
                    "[Q1.5.1] Given (p + 1)x² + 2px + (p + 2) = 0, determine the value of p if the roots of the equation are EQUAL.",
                    "numeric",
                    "-2",
                    [
                        "Set Δ = b² - 4ac = 0 with a = p + 1, b = 2p, c = p + 2.",
                        "(2p)² - 4(p + 1)(p + 2) = 0 → 4p² - 4(p² + 3p + 2) = 0 → -12p - 8 = 0 → p = -2/3! Also check Q1.5.2 (2 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q1.5.1 (4 marks) + Q1.5.2 (2 marks)]:\n"
                    "• [Q1.5.1 Equal Roots - 4 marks]:\n"
                    "  - Δ = (2p)² - 4(p + 1)(p + 2) = 0 (✓)\n"
                    "  - 4p² - 4(p² + 3p + 2) = 0 → -12p - 8 = 0 (✓✓)\n"
                    "  - p = -8/12 = -2/3 (✓)\n\n"
                    "• [Q1.5.2 Real, Rational & Unequal Roots - 2 marks]:\n"
                    "  - Need Δ > 0 and a perfect square: -12p - 8 > 0 → p < -2/3 (with p ≠ -1).\n"
                    "  - Example: p = -2 gives Δ = 16 = 4² (perfect square) → p = -2 (or any p < -2/3, p ≠ -1 making -12p - 8 a square) (✓✓)"
                )
            ]
        },

        {
            "paper_id": "math_eq_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q1 - Surds, Exponents & Real Roots)",
            "image_url": "/static/papers/math_eq_p3_exemplar2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q1.1.1] Given K = √(5 / (p + 2)) + p/3. Calculate the value of K when p = 3.",
                    "numeric",
                    "2",
                    [
                        "Substitute p = 3 into K: √(5 / (3 + 2)) + 3/3.",
                        "√(5/5) + 1 = √1 + 1 = 2 (a rational number!). Also check Q1.1.2 (p > -2, 1 mark) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q1.1.1 (2 marks) + Q1.1.2 (1 mark)]:\n"
                    "• [Q1.1.1 Show K is Rational if p = 3 - 2 marks]:\n"
                    "  - K = √(5 / (3 + 2)) + 3/3 = √(5/5) + 1 = √1 + 1 = 2 (✓)\n"
                    "  - Since 2 = 2/1 can be written as a ratio of two integers, K is rational. (✓)\n\n"
                    "• [Q1.1.2 Values of p for K to be Real - 1 mark]:\n"
                    "  - Denominator cannot be 0 and expression inside square root must be ≥ 0:\n"
                    "  - p + 2 > 0 → p > -2 (✓)"
                ),
                (
                    2,
                    "[Q1.2.1] Solve for x (correct to TWO decimal places): 3x² = 4x + 2. Enter the POSITIVE root.",
                    "numeric",
                    "1.72",
                    [
                        "Write in standard form: 3x² - 4x - 2 = 0.",
                        "Use quadratic formula: x = [4 ± √((-4)² - 4(3)(-2))] / 6 = (4 ± √40) / 6."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 3x² - 4x - 2 = 0 → x = [4 ± √((-4)² - 4(3)(-2))] / 2(3) (✓)\n"
                    "• x = (4 ± √40) / 6 → x = 1,72 or x = -0,39 → Positive root = 1,72 (✓)"
                ),
                (
                    4,
                    "[Q1.2.2] Solve for x: x² + 10x > -21. Enter the LARGER critical value.",
                    "numeric",
                    "-3",
                    [
                        "Bring -21 to LHS: x² + 10x + 21 > 0.",
                        "Factorise (x + 7)(x + 3) > 0 → critical values x = -7 and x = -3 (solution: x < -7 or x > -3)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• x² + 10x + 21 > 0 (✓)\n"
                    "• (x + 7)(x + 3) > 0 (✓)\n"
                    "• Critical values: x = -7 and x = -3 → x < -7 or x > -3 (✓✓)"
                ),
                (
                    5,
                    "[Q1.2.3] Solve for x: √(x² - 5) = 2√x (enter ONLY the valid solution).",
                    "numeric",
                    "5",
                    [
                        "Square both sides: x² - 5 = 4x → x² - 4x - 5 = 0.",
                        "Factorise (x - 5)(x + 1) = 0 → test both in √(x² - 5) = 2√x (remember √(-1) is non-real!)."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• (√(x² - 5))² = (2√x)² → x² - 5 = 4x (✓)\n"
                    "• x² - 4x - 5 = 0 → (x - 5)(x + 1) = 0 (✓✓)\n"
                    "• x = 5 or x = -1 (✓)\n"
                    "• Check x = -1: √(-1) is undefined/non-real (invalid). Valid solution: x = 5 only (✓)"
                ),
                (
                    4,
                    "[Q1.2.4] Solve for x: 3^(x + 1) + 3^(x - 1) = 10/9.",
                    "numeric",
                    "-1",
                    [
                        "Factor out 3^x: 3^x(3¹ + 3⁻¹) = 10/9.",
                        "3^x(3 + 1/3) = 10/9 → 3^x(10/3) = 10/9 → 3^x = 1/3 = 3⁻¹."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 3^x · 3 + 3^x · 3⁻¹ = 10/9 (✓)\n"
                    "• 3^x (3 + 1/3) = 10/9 → (10/3) · 3^x = 10/9 (✓)\n"
                    "• 3^x = (10/9) × (3/10) = 1/3 = 3⁻¹ (✓)\n"
                    "• x = -1 (✓)"
                ),
                (
                    7,
                    "[Q1.3.1 & Q1.3.2] Given x + y = 2 and y + 1 = -3 / (x - 1), determine the value of (1/x + 1/y).",
                    "numeric",
                    "-2",
                    [
                        "Substitute y = 2 - x into y + 1 = -3 / (x - 1): (3 - x)(x - 1) = -3 → -x² + 4x - 3 = -3 → x² - 4x = 0.",
                        "So x = 4 (giving y = -2) or x = 0 (giving y = 2, where 1/x is undefined). For (4 ; -2): 1/4 + 1/(-2) = -1/4 = -0,25! Check Q1.3.1 & Q1.3.2 in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q1.3.1 (5 marks) + Q1.3.2 (2 marks)]:\n"
                    "• [Q1.3.1 Solve for x and y - 5 marks]:\n"
                    "  - y = 2 - x (✓)\n"
                    "  - (2 - x) + 1 = -3 / (x - 1) → (3 - x)(x - 1) = -3 (✓)\n"
                    "  - 3x - 3 - x² + x = -3 → -x² + 4x = 0 → x(x - 4) = 0 (✓)\n"
                    "  - x = 0 or x = 4 → y = 2 or y = -2 (✓✓)\n\n"
                    "• [Q1.3.2 Value of (1/x + 1/y) - 2 marks]:\n"
                    "  - Note: (1/x + 1/y) = (y + x) / (xy). For (4 ; -2): 2 / (4 × -2) = 2 / -8 = -1/4 (-0,25) (✓✓)\n"
                    "  - (Note: for x = 0, 1/x is undefined, so only x = 4, y = -2 is valid)."
                ),
                (
                    8,
                    "[Q1.4.1 & Q1.4.2] Given 2mx² - (m - 2)x + m + 1 = 0 (m ≠ 0), determine the value(s) of m for which the equation has REAL roots. Enter the larger critical value of m (as a decimal).",
                    "numeric",
                    "0.29",
                    [
                        "For real roots, Δ = b² - 4ac ≥ 0: [-(m - 2)]² - 4(2m)(m + 1) ≥ 0.",
                        "m² - 4m + 4 - 8m² - 8m ≥ 0 → -7m² - 12m + 4 ≥ 0 → 7m² + 12m - 4 ≤ 0 → (7m - 2)(m + 2) ≤ 0 → -2 ≤ m ≤ 2/7 (≈ 0,29)!"
                    ],
                    "STEP-BY-STEP MEMO [Q1.4.1 (6 marks) + Q1.4.2 (2 marks)]:\n"
                    "• [Q1.4.1 Real Roots (Δ ≥ 0) - 6 marks]:\n"
                    "  - Δ = [-(m - 2)]² - 4(2m)(m + 1) ≥ 0 (✓)\n"
                    "  - m² - 4m + 4 - 8m² - 8m ≥ 0 → -7m² - 12m + 4 ≥ 0 (✓)\n"
                    "  - 7m² + 12m - 4 ≤ 0 → (7m - 2)(m + 2) ≤ 0 (✓✓)\n"
                    "  - Critical values: m = -2 and m = 2/7 (≈ 0,29) → -2 ≤ m ≤ 2/7 (m ≠ 0) (✓✓)\n\n"
                    "• [Q1.4.2 Two Real Roots Opposite in Sign if m < 0 - 2 marks]:\n"
                    "  - Product of roots = c/a = (m + 1) / (2m) < 0.\n"
                    "  - Since m < 0, denominator 2m < 0, so numerator m + 1 > 0 → m > -1.\n"
                    "  - Combined with -2 ≤ m ≤ 2/7 and m < 0: -1 < m < 0 (✓✓)"
                )
            ]
        }
    ],

            "3. Number Patterns": [
        {
            "paper_id": "math_pat_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q3 - Matches & Linear Pattern)",
            "image_url": "/static/papers/math_pat_p1_matches.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1.1] From the table (1 triangle = 3 matches, 2 = 5, 3 = 7), write down the numerical value of B (for 5 triangles).",
                    "numeric",
                    "11",
                    [
                        "Each new triangle adds 2 matches (constant first difference d = 2).",
                        "A (4 triangles) = 7 + 2 = 9, and B (5 triangles) = 9 + 2."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• A = 9 (✓)\n"
                    "• B = 11 (✓)"
                ),
                (
                    2,
                    "[Q3.1.2] Determine a formula to represent the general term Tn of the matchstick pattern (enter in terms of n, e.g. 2*n + 1).",
                    "algebraic",
                    "2*n + 1",
                    [
                        "Use the linear pattern formula Tn = a + (n - 1)d with first term a = 3 and common difference d = 2.",
                        "Tn = 3 + (n - 1)(2) = 2n + 1."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Tn = a + (n - 1)d = 3 + (n - 1)(2) (✓)\n"
                    "• Tn = 2n + 1 (✓)"
                ),
                (
                    2,
                    "[Q3.1.3] How many matches are required to create 100 triangles?",
                    "numeric",
                    "201",
                    [
                        "Substitute n = 100 into Tn = 2n + 1.",
                        "T₁₀₀ = 2(100) + 1."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• T₁₀₀ = 2(100) + 1 (✓)\n"
                    "• = 201 matches (✓)"
                ),
                (
                    2,
                    "[Q3.1.4] How many triangles can be made with 305 matches?",
                    "numeric",
                    "152",
                    [
                        "Set Tn = 305: 2n + 1 = 305.",
                        "2n = 304 → n = 304 / 2."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 2n + 1 = 305 → 2n = 304 (✓)\n"
                    "• n = 152 triangles (✓)"
                ),
                (
                    4,
                    "[Q3.2] The first 3 terms of a linear number pattern are: 2x² + 5x + 5 ; 2x² + 5x + 2 and 3x² + 4x - 3. Determine the POSITIVE value of x.",
                    "numeric",
                    "2",
                    [
                        "In a linear pattern, the first difference is constant: T₂ - T₁ = T₃ - T₂.",
                        "T₂ - T₁ = -3. Set T₃ - T₂ = -3: (3x² + 4x - 3) - (2x² + 5x + 2) = -3 → x² - x - 2 = 0 → (x - 2)(x + 1) = 0."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Constant first difference: T₂ - T₁ = T₃ - T₂ (✓)\n"
                    "• -3 = x² - x - 5 → x² - x - 2 = 0 (✓)\n"
                    "• (x - 2)(x + 1) = 0 (✓)\n"
                    "• x = 2 or x = -1 → Positive value: x = 2 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_pat_p2",
            "title": "Grade 11 Paper 1 (Q3 - Pyramid of Cans Quadratic Pattern)",
            "image_url": "/static/papers/math_pat_p2_cans.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[Q3.1] Determine an expression for the FIRST value in the nth row of the pattern (1 ; 2 ; 5 ; 10 ; ...) in the form Tn = an² + bn + c (enter in terms of n, e.g. n^2 - 2*n + 2).",
                    "algebraic",
                    "n**2 - 2*n + 2",
                    [
                        "First differences: 1, 3, 5. Second difference: 2a = 2 -> a = 1.",
                        "3a + b = 1 -> b = -2; a + b + c = 1 -> c = 2."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Pattern: 1 ; 2 ; 5 ; 10 → First diffs: 1 ; 3 ; 5 → 2a = 2 → a = 1 (✓)\n"
                    "• 3(1) + b = 1 → b = -2; 1 - 2 + c = 1 → c = 2 (✓✓)\n"
                    "• Tn = n² - 2n + 2 (✓)"
                ),
                (
                    2,
                    "[Q3.2] Write down the number of the first can in the 50th row.",
                    "numeric",
                    "2402",
                    [
                        "Substitute n = 50 into Tn = n² - 2n + 2.",
                        "T₅₀ = 50² - 2(50) + 2."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• T₅₀ = (50)² - 2(50) + 2 = 2500 - 100 + 2 = 2402 (✓✓)"
                ),
                (
                    2,
                    "[Q3.3] In which row will the LAST numbered can be 121?",
                    "numeric",
                    "11",
                    [
                        "Last numbers in each row: 1, 4, 9, 16 (n²).",
                        "Solve n² = 121."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Last can in Row n is n² → n² = 121 → n = 11 (11th row) (✓✓)"
                ),
                (
                    3,
                    "[Q3.4] If this pattern continues consistently, which row would have 241 cans?",
                    "numeric",
                    "121",
                    [
                        "Number of cans per row: 1, 3, 5, 7 (Tn = 2n - 1).",
                        "Solve 2n - 1 = 241."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Cans per row: 1 ; 3 ; 5 ; 7 → Tn = 2n - 1 (✓)\n"
                    "• 2n - 1 = 241 → 2n = 242 → n = 121 (121st row) (✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_pat_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q3 - Trig Ratio & Linear Pattern)",
            "image_url": "/static/papers/math_pat_p3_trig_linear.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1.1 & Q3.1.2] Given the pattern: tan x ; sin x ; sin x·cos x ; ... Write down the fourth term (T₄) of the pattern (enter in simplest form like sin(x)*cos(x)^2).",
                    "algebraic",
                    "sin(x)*cos(x)**2",
                    [
                        "Each term is multiplied by cos x.",
                        "Multiply T₃ = sin x·cos x by cos x."
                    ],
                    "STEP-BY-STEP MEMO [Q3.1.1 (1 mark) + Q3.1.2 (1 mark)]:\n"
                    "• [Q3.1.1 - 1 mark]: Multiply the previous term by cos x. (✓)\n"
                    "• [Q3.1.2 - 1 mark]: T₄ = sin x · cos²x (✓)"
                ),
                (
                    4,
                    "[Q3.2.1] Given the pattern: -1 ; 2 ; 5 ; 8 ; ... Determine an expression for the nth term of this pattern (enter in terms of n, e.g. 3*n - 4).",
                    "algebraic",
                    "3*n - 4",
                    [
                        "First term a = -1 and common difference d = 3.",
                        "Tn = -1 + (n - 1)(3)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• a = -1 and d = 3 (✓✓)\n"
                    "• Tn = -1 + (n - 1)(3) = 3n - 4 (✓✓)"
                ),
                (
                    2,
                    "[Q3.2.2] Which term of the pattern (-1 ; 2 ; 5 ; 8 ; ...) will be equal to 161?",
                    "numeric",
                    "55",
                    [
                        "Set 3n - 4 = 161.",
                        "3n = 165 → n = 55."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 3n - 4 = 161 → 3n = 165 → n = 55 (✓✓)"
                )
            ]
        },
                {
                    "paper_id": "math_pat_p4",
                    "title": "Grade 11 Exemplar Paper 1 (Q4 - Quadratic Pattern -1 ; x ; 3 ; x + 8)",
                    "image_url": "/static/papers/math_pat_p4_quad1.png",
                    "youtube_url": "https://youtube.com",
                    "questions": [
                        (
                            4,
                            "[Q4.1] The first four terms of a quadratic number pattern are: -1 ; x ; 3 ; x + 8 ; ... Calculate the value of x.",
                            "numeric",
                            "0",
                            [
                                "First differences: d₁ = x + 1, d₂ = 3 - x, d₃ = x + 5.",
                                "Set second differences equal: (3 - x) - (x + 1) = (x + 5) - (3 - x) → 2 - 2x = 2x + 2 → 4x = 0."
                            ],
                            "STEP-BY-STEP MEMO [4 marks]:\n"
                            "• First differences: (x + 1) ; (3 - x) ; (x + 5) (✓)\n"
                            "• (3 - x) - (x + 1) = (x + 5) - (3 - x) → 2 - 2x = 2x + 2 (✓✓)\n"
                            "• x = 0 (pattern: -1 ; 0 ; 3 ; 8 ; ...) (✓)"
                        ),
                        (
                            6,
                            "[Q4.2] Show that the nth term can be written as Tn = (n - 1)² - 1. When expanded into standard form an² + bn + c, what is the value of b?",
                            "numeric",
                            "-2",
                            [
                                "Using -1 ; 0 ; 3 ; 8: first differences are 1, 3, 5 and second difference 2a = 2 → a = 1.",
                                "3(1) + b = 1 → b = -2, and 1 - 2 + c = -1 → c = 0, so Tn = n² - 2n = (n - 1)² - 1."
                            ],
                            "STEP-BY-STEP MEMO [6 marks]:\n"
                            "• Pattern: -1 ; 0 ; 3 ; 8 → First diffs: 1 ; 3 ; 5 → 2a = 2 → a = 1 (✓✓)\n"
                            "• 3(1) + b = 1 → b = -2; 1 - 2 + c = -1 → c = 0 (✓✓)\n"
                            "• Tn = n² - 2n = (n - 1)² - 1 (✓✓)"
                        ),
                        (
                            2,
                            "[Q4.3] Calculate the value of the 65th term (T₆₅) of the pattern.",
                            "numeric",
                            "4095",
                            [
                                "Substitute n = 65 into Tn = (n - 1)² - 1.",
                                "T₆₅ = (65 - 1)² - 1 = 64² - 1 = 4096 - 1."
                            ],
                            "STEP-BY-STEP MEMO [2 marks]:\n"
                            "• T₆₅ = (65 - 1)² - 1 = 64² - 1 = 4096 - 1 = 4095 (✓✓)"
                        ),
                        (
                            4,
                            "[Q4.4] What is the value of the FIRST term of the pattern that is greater than 9 800?",
                            "numeric",
                            "9999",
                            [
                                "Solve (n - 1)² - 1 > 9 800 → (n - 1)² > 9 801 → n - 1 > 99 (since √9801 = 99).",
                                "So n > 100 → first integer term is n = 101: T₁₀₁ = (101 - 1)² - 1 = 100² - 1."
                            ],
                            "STEP-BY-STEP MEMO [4 marks]:\n"
                            "• (n - 1)² - 1 > 9 800 → (n - 1)² > 9 801 → n - 1 > 99 → n > 100 (✓✓✓)\n"
                            "• First term is n = 101: T₁₀₁ = 100² - 1 = 9 999 (✓)"
                        )
                    ]
                },
                {
                    "paper_id": "math_pat_p5",
                    "title": "Grade 11 Paper 1 (Q4 - Quadratic Pattern 4 ; 9 ; x ; 37)",
                    "image_url": "/static/papers/math_pat_p5_quad2.png",
                    "youtube_url": "https://youtube.com",
                    "questions": [
                        (
                            4,
                            "[Q4.1] Given the quadratic pattern: 4 ; 9 ; x ; 37 ; ... Calculate the value of x.",
                            "numeric",
                            "20",
                            [
                                "First differences: d₁ = 5, d₂ = x - 9, d₃ = 37 - x.",
                                "Set second differences equal: (x - 9) - 5 = (37 - x) - (x - 9) → x - 14 = 46 - 2x → 3x = 60."
                            ],
                            "STEP-BY-STEP MEMO [4 marks]:\n"
                            "• (x - 9) - 5 = (37 - x) - (x - 9) → x - 14 = 46 - 2x (✓✓)\n"
                            "• 3x = 60 → x = 20 (✓✓)"
                        ),
                        (
                            4,
                            "[Q4.2] If x = 20, the first difference between term n and term (n + 1) is 599. Calculate the value of n (the position of the first of the two consecutive terms).",
                            "numeric",
                            "100",
                            [
                                "First differences form a linear pattern: 5 ; 11 ; 17 ; ... with general term d_n = 6n - 1.",
                                "Set 6n - 1 = 599 → 6n = 600 → n = 100 (between T₁₀₀ and T₁₀₁)."
                            ],
                            "STEP-BY-STEP MEMO [4 marks]:\n"
                            "• First differences: 5 ; 11 ; 17 → d_n = 6n - 1 (✓✓)\n"
                            "• 6n - 1 = 599 → n = 100 (between T₁₀₀ and T₁₀₁) (✓✓)"
                        ),
                        (
                            6,
                            "[Q4.3.2] If Tn = 3n² - 4n + 5, determine the minimum value of Tn for n ∈ ℕ (this gives the lower bound of the range).",
                            "numeric",
                            "4",
                            [
                                "First note Q4.3.1 (3 marks): Local MINIMUM because a = 3 > 0 (concave up parabola).",
                                "Axis of symmetry: n = 4/6 = 2/3. Since n ∈ {1, 2, 3...}, minimum occurs at n = 1: T₁ = 3(1)² - 4(1) + 5 = 4."
                            ],
                            "STEP-BY-STEP MEMO [Q4.3.1 (3 marks) + Q4.3.2 (3 marks)]:\n"
                            "• [Q4.3.1 - 3 marks]: Local MINIMUM because a = 3 > 0 (concave up). (✓✓✓)\n"
                            "• [Q4.3.2 - 3 marks]: Turning point at n = 2/3; since n ∈ ℕ, minimum is at n = 1: T₁ = 4 → Range: Tn ≥ 4. (✓✓✓)"
                        ),
                        (
                            3,
                            "[Q4.4] Determine if there is a common value for n where 6n - 1 = 3n² - 4n + 5 (answer YES or NO).",
                            "text",
                            "no",
                            [
                                "Set 3n² - 4n + 5 = 6n - 1 → 3n² - 10n + 6 = 0.",
                                "n = (10 ± √28) / 6 ≈ 2,55 or 0,78 — not a natural number (n ∉ ℕ)."
                            ],
                            "STEP-BY-STEP MEMO [3 marks]:\n"
                            "• 3n² - 10n + 6 = 0 → n = (10 ± √28) / 6 ≈ 2,55 or 0,78 ∉ ℕ → NO common value. (✓✓✓)"
                        )
                    ]
                },
                {
                    "paper_id": "math_pat_p6",
                    "title": "Grade 11 Exemplar Paper 1 (Q4 - Grid Squares & Athlete Distance)",
                    "image_url": "/static/papers/math_pat_p6_grid_athlete.png",
                    "youtube_url": "https://youtube.com",
                    "questions": [
                        (
                            1,
                            "[Q4.1.1] Determine the total number of small squares in Figure 5 (Figure 1 has 1, Figure 2 has 4, Figure 3 has 9).",
                            "numeric",
                            "25",
                            [
                                "Figure n has n² small squares.",
                                "Figure 5 = 5²."
                            ],
                            "STEP-BY-STEP MEMO [1 mark]:\n"
                            "• Figure 5 has 5² = 25 small squares (✓)"
                        ),
                        (
                            5,
                            "[Q4.1.2 & Q4.1.3] How many dots will there be in Figure 7? (Note: Figure 1 has 4 dots, Figure 2 has 9 dots, Figure 3 has 16 dots).",
                            "numeric",
                            "64",
                            [
                                "General term for dots in Figure n is (n + 1)².",
                                "Figure 7 = (7 + 1)² = 8²."
                            ],
                            "STEP-BY-STEP MEMO [Q4.1.2 (1 mark) + Q4.1.3 (4 marks)]:\n"
                            "• [Q4.1.2 - 1 mark]: (7 + 1)² = 8² = 64 dots (✓)\n"
                            "• [Q4.1.3 - 4 marks]: Pattern 4 ; 9 ; 16 → 2a = 2 → a = 1, b = 2, c = 1 → Tn = n² + 2n + 1 = (n + 1)² (✓✓✓✓)"
                        ),
                        (
                            2,
                            "[Q4.2.1] From the athlete's distance table (17 ; 10 ; 5 ; 2 ; r ; s), determine the value of s (distance at n = 6 seconds).",
                            "numeric",
                            "2",
                            [
                                "First differences: -7, -5, -3, -1, +1.",
                                "r = 2 - 1 = 1; s = 1 + 1 = 2."
                            ],
                            "STEP-BY-STEP MEMO [2 marks]:\n"
                            "• r = 1 (✓) and s = 2 (✓)"
                        ),
                        (
                            4,
                            "[Q4.2.2] Determine the expression for d(n) = an² + bn + c (enter in terms of n, e.g. n^2 - 10*n + 26).",
                            "algebraic",
                            "n**2 - 10*n + 26",
                            [
                                "2a = 2 → a = 1; 3(1) + b = -7 → b = -10.",
                                "1 - 10 + c = 17 → c = 26."
                            ],
                            "STEP-BY-STEP MEMO [4 marks]:\n"
                            "• a = 1, b = -10, c = 26 → d(n) = n² - 10n + 26 (✓✓✓✓)"
                        ),
                        (
                            2,
                            "[Q4.2.3] How far (in metres) is the athlete from P when n = 8 seconds?",
                            "numeric",
                            "10",
                            [
                                "Substitute n = 8 into d(n) = n² - 10n + 26.",
                                "d(8) = 64 - 80 + 26."
                            ],
                            "STEP-BY-STEP MEMO [2 marks]:\n"
                            "• d(8) = (8)² - 10(8) + 26 = 10 m (✓✓)"
                        ),
                        (
                            3,
                            "[Q4.2.4] Mikayla claims the pattern WILL have a minimum value; Jack claims it will NOT. Who is correct? (Enter MIKAYLA or JACK).",
                            "text",
                            "mikayla",
                            [
                                "In d(n) = n² - 10n + 26, a = +1 > 0 (concave up parabola).",
                                "Turning point is at n = 5 seconds (n ∈ ℕ), giving minimum distance d(5) = 1 m."
                            ],
                            "STEP-BY-STEP MEMO [3 marks]:\n"
                            "• MIKAYLA is correct: a = 1 > 0 gives a minimum turning point at n = -(-10)/2(1) = 5 s, where d(5) = 1 m. (✓✓✓)"
                        )
                    ]
                }
            ],

        "4. Functions and Graphs": [
        {
            "paper_id": "math_func_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q6 - Exponential Function f(x) = a·b^x)",
            "image_url": "/static/papers/math_func_p1_exp.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.2] Given f(x) = a·b^x, write down the equation of the horizontal asymptote of f (enter ONLY the number, e.g. 0).",
                    "numeric",
                    "0",
                    [
                        "First note Q6.1 (1 mark): Domain of f is x ∈ ℝ (all real numbers).",
                        "For an exponential function f(x) = a·b^x + q with q = 0, the horizontal asymptote is y = 0."
                    ],
                    "STEP-BY-STEP MEMO [Q6.1 (1 mark) + Q6.2 (1 mark)]:\n"
                    "• [Q6.1 Domain - 1 mark]: x ∈ ℝ (or (-∞ ; ∞)) (✓)\n"
                    "• [Q6.2 Asymptote - 1 mark]: y = 0 (the x-axis) (✓)"
                ),
                (
                    2,
                    "[Q6.3] If b = 3/4 and P(2 ; 144) lies on f(x) = a·b^x, calculate the value of a.",
                    "numeric",
                    "256",
                    [
                        "Substitute x = 2, y = 144, and b = 3/4 into y = a·b^x: 144 = a(3/4)².",
                        "144 = a(9/16) → a = 144 × (16 / 9) = 16 × 16."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• 144 = a(3/4)² → 144 = (9/16)a (✓)\n"
                    "• a = 144 × (16/9) = 256 (✓)"
                ),
                (
                    6,
                    "[Q6.5] The graph of g is obtained by reflecting f in the y-axis. Is g an INCREASING or DECREASING function? (Enter INCREASING or DECREASING).",
                    "text",
                    "increasing",
                    [
                        "Reflecting in the y-axis replaces x with -x: g(x) = f(-x) = 256(3/4)^(-x) = 256(4/3)^x.",
                        "Since a = 256 > 0 and the new base 4/3 > 1, g(x) is INCREASING! Also check Q6.4 & Q6.6 proof in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q6.4 (1 mark) + Q6.5 (2 marks) + Q6.6 (3 marks)]:\n"
                    "• [Q6.4 Equation of g - 1 mark]: g(x) = 256(4/3)^x (or g(x) = 256(3/4)^(-x)) (✓)\n\n"
                    "• [Q6.5 Increasing or Decreasing - 2 marks]:\n"
                    "  - INCREASING function (✓)\n"
                    "  - Reason: The base b = 4/3 > 1 (and a = 256 > 0), so y increases as x increases. (✓)\n\n"
                    "• [Q6.6 Proof - 3 marks]:\n"
                    "  - LHS = [f(x)]² - [f(-x)]² = (a·b^x)² - (a·b^(-x))² = a²·b^(2x) - a²·b^(-2x) (✓)\n"
                    "  - RHS = a·f(2x) - a·f(-2x) = a(a·b^(2x)) - a(a·b^(-2x)) = a²·b^(2x) - a²·b^(-2x) (✓)\n"
                    "  - Therefore LHS = RHS for all values of x. (✓)"
                )
            ]
        },
            {
                "paper_id": "math_func_p2",
                "title": "Grade 11 Exemplar Paper 1 (Q6 - Hyperbola f(x) = 3/(x + 2) - 1)",
                "image_url": "/static/papers/math_func_p2_hyp.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        2,
                        "[Q6.1] Given f(x) = 3/(x + 2) - 1, calculate the value of k if (k ; 2) is a point on f.",
                        "numeric",
                        "-1",
                        [
                            "Substitute x = k and y = 2 into y = 3/(x + 2) - 1: 2 = 3/(k + 2) - 1.",
                            "Add 1 to both sides: 3 = 3/(k + 2) → k + 2 = 1 → k = -1."
                        ],
                        "STEP-BY-STEP MEMO [2 marks]:\n"
                        "• 2 = 3/(k + 2) - 1 → 3 = 3/(k + 2) (✓)\n"
                        "• k + 2 = 1 → k = -1 (✓)"
                    ),
                    (
                        5,
                        "[Q6.3] Calculate the y-intercept of f(x) = 3/(x + 2) - 1 (enter ONLY the y-value, e.g. 0.5).",
                        "numeric",
                        "0.5",
                        [
                            "Set x = 0: y = 3/(0 + 2) - 1 = 3/2 - 1 = 1/2 = 0,5.",
                            "Also check Q6.2 (asymptotes x = -2 and y = -1, 2 marks) and Q6.4 (x-intercept (1 ; 0), 2 marks) in the memo."
                        ],
                        "STEP-BY-STEP MEMO [Q6.2 (2 marks) + Q6.3 (1 mark) + Q6.4 (2 marks)]:\n"
                        "• [Q6.2 Asymptotes - 2 marks]: Vertical asymptote: x = -2 (✓); Horizontal asymptote: y = -1 (✓)\n"
                        "• [Q6.3 y-intercept - 1 mark]: Set x = 0 → y = 3/2 - 1 = 1/2 (0,5) → (0 ; 0,5) (✓)\n"
                        "• [Q6.4 x-intercept - 2 marks]: Set y = 0 → 3/(x + 2) = 1 → x + 2 = 3 → x = 1 → (1 ; 0) (✓✓)"
                    ),
                    (
                        6,
                        "[Q6.6] Determine the equation of the axis of symmetry of f(x) = 3/(x + 2) - 1 with a NEGATIVE gradient (enter in the form -x - 3).",
                        "algebraic",
                        "-x - 3",
                        [
                            "The axis of symmetry with negative gradient is y = -(x - p) + q, passing through (-2 ; -1).",
                            "y = -(x + 2) - 1 = -x - 2 - 1 = -x - 3. Also check Q6.5 & Q6.7 in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q6.5 (3 marks) + Q6.6 (2 marks) + Q6.7 (1 mark)]:\n"
                        "• [Q6.5 Sketch - 3 marks]: Asymptotes at x = -2, y = -1; branches in 1st & 3rd quadrants of asymptotes; intercepts (0 ; 0,5) and (1 ; 0). (✓✓✓)\n"
                        "• [Q6.6 Axis of Symmetry (negative gradient) - 2 marks]: y = -(x + 2) - 1 → y = -x - 3 (✓✓)\n"
                        "• [Q6.7 Inequality 3/(x + 2) - 1 > -x - 3 - 1 mark]: Graph of f lies above line y = -x - 3 for x > -2 (✓)"
                    ),
                    (
                        3,
                        "[Q6.8] The graph of f(x) = 3/(x + 2) - 1 is reflected over the x-axis and shifted 4 units in the positive x-direction. Determine the new equation in simplest form (enter like -3/(x - 2) + 1).",
                        "algebraic",
                        "-3/(x - 2) + 1",
                        [
                            "Step 1 (reflect over x-axis): multiply f(x) by -1 → y = -3/(x + 2) + 1.",
                            "Step 2 (shift 4 units right): replace x with (x - 4) → y = -3/((x - 4) + 2) + 1 = -3/(x - 2) + 1."
                        ],
                        "STEP-BY-STEP MEMO [3 marks]:\n"
                        "• Reflect over x-axis: y = -[3/(x + 2) - 1] = -3/(x + 2) + 1 (✓)\n"
                        "• Translate 4 units right (x → x - 4): y = -3/((x - 4) + 2) + 1 (✓)\n"
                        "• Simplest form: y = -3/(x - 2) + 1 (✓)"
                    )
                ]
            },
            {
                "paper_id": "math_func_p3",
                "title": "Grade 11 Paper 1 (Q6 - Hyperbola f(x) = 2/(x - 2) + 1 & Exponential g(x) = (1/2)^x - 1)",
                "image_url": "/static/papers/math_func_p3_hyp_exp.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        3,
                        "[Q6.1 & Q6.2] Given f(x) = 2/(x - 2) + 1 and g(x) = (1/2)^x - 1, write down the y-value of the horizontal asymptote of g.",
                        "numeric",
                        "-1",
                        [
                            "First check Q6.1 (asymptotes of f are x = 2 and y = 1, 2 marks) in the memo.",
                            "For g(x) = (1/2)^x + q with q = -1, the horizontal asymptote is y = -1."
                        ],
                        "STEP-BY-STEP MEMO [Q6.1 (2 marks) + Q6.2 (1 mark)]:\n"
                        "• [Q6.1 Asymptotes of f - 2 marks]: Vertical asymptote: x = 2 (✓); Horizontal asymptote: y = 1 (✓)\n"
                        "• [Q6.2 Asymptote of g - 1 mark]: y = -1 (✓)"
                    ),
                    (
                        6,
                        "[Q6.6] Determine the equation of h, the axis of symmetry of f(x) = 2/(x - 2) + 1 with a NEGATIVE gradient (enter in the form -x + 3).",
                        "algebraic",
                        "-x + 3",
                        [
                            "The axis of symmetry passes through the intersection of asymptotes (2 ; 1) with gradient m = -1.",
                            "y = -(x - 2) + 1 = -x + 2 + 1 = -x + 3. Also check Q6.3 (sketch), Q6.4 (domain), and Q6.5 (range) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q6.3 (4 marks) + Q6.4 (1 mark) + Q6.5 (1 mark) + Q6.6 (2 marks)]:\n"
                        "• [Q6.3 Sketch - 4 marks]: f has asymptotes x = 2, y = 1 and passes through (0 ; 0); g has asymptote y = -1 and passes through (0 ; 0) (decreasing curve). (✓✓✓✓)\n"
                        "• [Q6.4 Domain of f - 1 mark]: x ∈ ℝ, x ≠ 2 (✓)\n"
                        "• [Q6.5 Range of g - 1 mark]: y > -1 (or (-1 ; ∞)) (✓)\n"
                        "• [Q6.6 Axis of symmetry h - 2 marks]: y = -(x - 2) + 1 → y = -x + 3 (✓✓)"
                    ),
                    (
                        4,
                        "[Q6.8] Calculate the distance between the intersection of f with g at K(0 ; 0) and the intersection of the asymptotes of f at (2 ; 1) (round to 2 decimal places).",
                        "numeric",
                        "2.24",
                        [
                            "First note Q6.7 (2 marks): p(x) = 2/x shifted 2 units right and 1 unit up gives f(x).",
                            "Distance between (0 ; 0) and (2 ; 1): d = √[(2 - 0)² + (1 - 0)²] = √(4 + 1) = √5 ≈ 2,24."
                        ],
                        "STEP-BY-STEP MEMO [Q6.7 (2 marks) + Q6.8 (2 marks)]:\n"
                        "• [Q6.7 Transformation from p(x) = 2/x to f - 2 marks]: Translated 2 units to the right and 1 unit upwards. (✓✓)\n"
                        "• [Q6.8 Distance - 2 marks]: d = √[(2 - 0)² + (1 - 0)²] = √5 ≈ 2,24 units (✓✓)"
                    ),
                    (
                        3,
                        "[Q6.9] The graph of g intersects f at K(0 ; 0). Determine K', the point of intersection of f(x - 3) and g(x - 3). Enter the x-coordinate of K'.",
                        "numeric",
                        "3",
                        [
                            "Replacing x with (x - 3) translates both graphs 3 units to the RIGHT.",
                            "K(0 ; 0) shifts 3 units right to K'(0 + 3 ; 0) = (3 ; 0). Also check Q6.10 (f(x)·g(x) ≥ 0) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q6.9 (2 marks) + Q6.10 (1 mark)]:\n"
                        "• [Q6.9 Point K' - 2 marks]: Both graphs shift 3 units right → K'(3 ; 0) (✓✓)\n"
                        "• [Q6.10 f(x)·g(x) ≥ 0 - 1 mark]: Both graphs are above/on the x-axis for x ≤ 0, and both are below the x-axis for 0 ≤ x < 2 → Answer: x < 2 (or (-∞ ; 2)) (✓)"
                    )
                ]
            },
            {
                "paper_id": "math_func_p4",
                "title": "Grade 11 Exemplar Paper 1 (Q7 - Parabola f(x) = -x² - 4x + 5 & Line g)",
                "image_url": "/static/papers/math_func_p4_parabola1.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        1,
                        "[Q7.1] Given f(x) = -x² - 4x + 5 and g(x) = x + q intersect at the y-intercept M of f, write down the value of q.",
                        "numeric",
                        "5",
                        [
                            "Point M is the y-intercept of both f and g.",
                            "Set x = 0 in f(x): M = (0 ; 5), so the y-intercept q of g(x) = x + q is 5."
                        ],
                        "STEP-BY-STEP MEMO [1 mark]:\n"
                        "• M is the y-intercept of f: f(0) = 5 → M(0 ; 5) → q = 5 (✓)"
                    ),
                    (
                        3,
                        "[Q7.2] Calculate the length of line segment EP (the distance between the x-intercepts E and P of f(x) = -x² - 4x + 5).",
                        "numeric",
                        "6",
                        [
                            "Set -x² - 4x + 5 = 0 → x² + 4x - 5 = 0 → (x + 5)(x - 1) = 0.",
                            "E(-5 ; 0) and P(1 ; 0) → Length EP = 1 - (-5) = 6 units."
                        ],
                        "STEP-BY-STEP MEMO [3 marks]:\n"
                        "• -x² - 4x + 5 = 0 → (x + 5)(x - 1) = 0 → E(-5 ; 0) and P(1 ; 0) (✓✓)\n"
                        "• Length EP = 1 - (-5) = 6 units (✓)"
                    ),
                    (
                        5,
                        "[Q7.3 & Q7.4] Determine the y-coordinate of the turning point N of f(x) = -x² - 4x + 5.",
                        "numeric",
                        "9",
                        [
                            "Axis of symmetry: x = -b / (2a) = -(-4) / 2(-1) = -2.",
                            "Substitute x = -2 into f(x): f(-2) = -(-2)² - 4(-2) + 5 = -4 + 8 + 5 = 9. Also check Q7.4 (line h: y = -x + 7) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.3 (2 marks) + Q7.4 (3 marks)]:\n"
                        "• [Q7.3 Coordinates of N - 2 marks]: x = -(-4) / 2(-1) = -2; y = -(-2)² - 4(-2) + 5 = 9 → N(-2 ; 9) (✓✓)\n"
                        "• [Q7.4 Line h ⊥ g through N(-2 ; 9) - 3 marks]: m_g = 1 → m_h = -1; 9 = -1(-2) + c → c = 7 → y = -x + 7 (✓✓✓)"
                    ),
                    (
                        5,
                        "[Q7.5 & Q7.6] Calculate the length of vertical line NT (where T lies on g(x) = x + 5 along the axis of symmetry x = -2).",
                        "numeric",
                        "6",
                        [
                            "Find y-coordinate of T on g at x = -2: y_T = -2 + 5 = 3 → T(-2 ; 3).",
                            "Length NT = y_N - y_T = 9 - 3 = 6 units. Also check Q7.5 (average gradient between M(0 ; 5) and N(-2 ; 9) = -2) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.5 (2 marks) + Q7.6 (3 marks)]:\n"
                        "• [Q7.5 Average Gradient MN - 2 marks]: m = (9 - 5) / (-2 - 0) = 4 / -2 = -2 (✓✓)\n"
                        "• [Q7.6 Length of NT - 3 marks]: T(-2 ; -2 + 5) = T(-2 ; 3) → NT = 9 - 3 = 6 units (✓✓✓)"
                    ),
                    (
                        6,
                        "[Q7.7] Points S and M(0 ; 5) are symmetrical with respect to the axis of symmetry x = -2. Enter the x-coordinate of point S.",
                        "numeric",
                        "-4",
                        [
                            "M(0 ; 5) is 2 units to the right of x = -2, so its mirror image S is 2 units to the left: x = -2 - 2 = -4 (with same y = 5).",
                            "Also check Q7.8.1 (x = -5 or x = 0) and Q7.8.2 (x < -5 or x > 1) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.7 (3 marks) + Q7.8.1 (2 marks) + Q7.8.2 (1 mark)]:\n"
                        "• [Q7.7 Coordinates of S - 3 marks]: Midpoint of SM has x = -2 → (x_S + 0)/2 = -2 → x_S = -4, y_S = 5 → S(-4 ; 5) (✓✓✓)\n"
                        "• [Q7.8.1 f(x) - g(x) = 0 - 2 marks]: Intersection points E and M → x = -5 or x = 0 (✓✓)\n"
                        "• [Q7.8.2 f(x)·g(x) < 0 - 1 mark]: Opposite signs → x < -5 or x > 1 (✓)"
                    )
                ]
            },
            {
                "paper_id": "math_func_p5",
                "title": "Grade 11 Paper 1 (Q7 - Parabola f(x) = ax² + bx + c & Line g(x) = mx + q)",
                "image_url": "/static/papers/math_func_p5_parabola2.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        3,
                        "[Q7.1] Determine the equation of f(x) = ax² + bx + c given x-intercepts (1 ; 0) and (3 ; 0) and y-intercept (0 ; 4) (enter in standard form like (4/3)*x^2 - (16/3)*x + 4).",
                        "algebraic",
                        "(4/3)*x**2 - (16/3)*x + 4",
                        [
                            "Use root form: y = a(x - 1)(x - 3), then substitute (0 ; 4): 4 = a(0 - 1)(0 - 3) = 3a → a = 4/3.",
                            "Expand: y = (4/3)(x² - 4x + 3) = (4/3)x² - (16/3)x + 4."
                        ],
                        "STEP-BY-STEP MEMO [3 marks]:\n"
                        "• y = a(x - 1)(x - 3) → 4 = a(-1)(-3) = 3a → a = 4/3 (✓✓)\n"
                        "• y = (4/3)(x² - 4x + 3) = (4/3)x² - (16/3)x + 4 (✓)"
                    ),
                    (
                        8,
                        "[Q7.2] Determine the y-coordinate of D, the turning point of f (round to 2 decimal places).",
                        "numeric",
                        "-1.33",
                        [
                            "Axis of symmetry is midway between the x-intercepts 1 and 3: x_D = (1 + 3) / 2 = 2.",
                            "Substitute x = 2 into f(x): y_D = (4/3)(2 - 1)(2 - 3) = -4/3 ≈ -1,33. Also check Q7.3 (line p: y = -2x + 8/3) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.2 (3 marks) + Q7.3 (5 marks)]:\n"
                        "• [Q7.2 Coordinates of D - 3 marks]: x_D = (1 + 3)/2 = 2; y_D = (4/3)(1)(-1) = -4/3 (-1,33) → D(2 ; -4/3) (✓✓✓)\n"
                        "• [Q7.3 Line p ⊥ g through D(2 ; -4/3) - 5 marks]:\n"
                        "  - Gradient of g through R(-8 ; 0) and (0 ; 4): m_g = (4 - 0)/(0 - (-8)) = 1/2 (✓✓)\n"
                        "  - Perpendicular gradient: m_p = -2 (✓)\n"
                        "  - -4/3 = -2(2) + c → c = 8/3 → y = -2x + 8/3 (✓✓)"
                    ),
                    (
                        6,
                        "[Q7.4 & Q7.5] Calculate the size of angle KRO (in degrees, round to 2 decimal places), where g passes through R(-8 ; 0) and (0 ; 4).",
                        "numeric",
                        "26.57",
                        [
                            "Angle KRO is the angle of inclination of line g with the positive x-axis: tan(KRO) = m_g = 1/2 = 0,5.",
                            "KRO = tan⁻¹(0,5) = 26,57°. Also check Q7.5 (coordinates of K(35/8 ; 99/16)) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.4 (2 marks) + Q7.5 (4 marks)]:\n"
                        "• [Q7.4 Angle KRO - 2 marks]: tan(KRO) = m_g = 0,5 → KRO = tan⁻¹(0,5) = 26,57° (✓✓)\n"
                        "• [Q7.5 Coordinates of K - 4 marks]:\n"
                        "  - Set (4/3)x² - (16/3)x + 4 = (1/2)x + 4 → (4/3)x² - (35/6)x = 0 (✓✓)\n"
                        "  - x(8x - 35) = 0 → x = 0 or x = 35/8 (4,375); y_K = (1/2)(35/8) + 4 = 99/16 (6,19) → K(35/8 ; 99/16) (✓✓)"
                    ),
                    (
                        8,
                        "[Q7.7 & Q7.8.1] The graph of j(x) = ax - 8 passes through (-4 ; 0). Determine the value of a.",
                        "numeric",
                        "-2",
                        [
                            "Substitute x = -4 and y = 0 into y = ax - 8: 0 = a(-4) - 8 → 4a = -8 → a = -2.",
                            "Also check Q7.6 (1 < x < 3; x ≤ -8 or 1 ≤ x ≤ 3), Q7.7 (h(x) = (4/3)(x - 4)² - 13/3), and Q7.8.2 in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.6 (3 marks) + Q7.7 (2 marks) + Q7.8 (3 marks)]:\n"
                        "• [Q7.6.1 f(x) < 0 - 1 mark]: 1 < x < 3 (✓)\n"
                        "• [Q7.6.2 f(x)/g(x) ≥ 0 - 2 marks]: Same signs (and g(x) ≠ 0) → x < -8 or 1 ≤ x ≤ 3 (✓✓)\n"
                        "• [Q7.7 Equation of h - 2 marks]: Shift D(2 ; -4/3) 2 right & 3 down → D'(4 ; -13/3) → h(x) = (4/3)(x - 4)² - 13/3 (✓✓)\n"
                        "• [Q7.8.1 Value of a - 2 marks]: 0 = a(-4) - 8 → a = -2 (✓✓)\n"
                        "• [Q7.8.2 Transformation g to j - 1 mark]: Reflected over the x-axis (and/or y-axis) and stretched vertically by a factor of 4. (✓)"
                    )
                ]
            },
            {
                "paper_id": "math_func_p6",
                "title": "Grade 11 Exemplar Paper 1 (Q7 - Hyperbola f(x) = 2/(x + 4) - 1 & Reflections)",
                "image_url": "/static/papers/math_func_p6_hyp2.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        5,
                        "[Q7.1 & Q7.2] Given f(x) = 2/(x + 4) - 1, calculate the x-intercept of f (enter ONLY the x-value, e.g. -2).",
                        "numeric",
                        "-2",
                        [
                            "First check Q7.1 (asymptotes are x = -4 and y = -1, 2 marks) in the memo.",
                            "For the x-intercept, set y = 0: 2/(x + 4) - 1 = 0 → 2/(x + 4) = 1 → x + 4 = 2 → x = -2. Also check y-intercept (0 ; -0,5) in the memo!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.1 (2 marks) + Q7.2 (3 marks)]:\n"
                        "• [Q7.1 Asymptotes - 2 marks]: Vertical asymptote: x = -4 (✓); Horizontal asymptote: y = -1 (✓)\n"
                        "• [Q7.2 Intercepts with axes - 3 marks]:\n"
                        "  - y-intercept (x = 0): y = 2/(0 + 4) - 1 = 1/2 - 1 = -1/2 (-0,5) → (0 ; -0,5) (✓)\n"
                        "  - x-intercept (y = 0): 2/(x + 4) = 1 → x + 4 = 2 → x = -2 → (-2 ; 0) (✓✓)"
                    ),
                    (
                        5,
                        "[Q7.3 & Q7.4] The x-intercept (-2 ; 0) of f is reflected about the axis of symmetry y = -x - 5. Enter the y-coordinate of its image.",
                        "numeric",
                        "-3",
                        [
                            "To reflect (x ; y) across y = -x - 5: rewrite as x = -y - 5 and y = -x - 5.",
                            "x' = -(0) - 5 = -5, and y' = -(-2) - 5 = 2 - 5 = -3 → Image is (-5 ; -3)!"
                        ],
                        "STEP-BY-STEP MEMO [Q7.3 (3 marks) + Q7.4 (2 marks)]:\n"
                        "• [Q7.3 Sketch - 3 marks]: Asymptotes at x = -4 and y = -1; branches in 1st & 3rd quadrants of asymptotes; intercepts (-2 ; 0) and (0 ; -0,5). (✓✓✓)\n"
                        "• [Q7.4 Reflection about y = -x - 5 - 2 marks]:\n"
                        "  - Substitute (-2 ; 0) into x' = -y - 5 and y' = -x - 5:\n"
                        "  - x' = -0 - 5 = -5; y' = -(-2) - 5 = -3 → Image coordinates: (-5 ; -3) (✓✓)"
                    ),
                    (
                        2,
                        "[Q7.5 & Q7.6] Describe in words the transformation of f(x) = 2/(x + 4) - 1 to g(x) = -2/(x - 4) - 1. What is the vertical asymptote of g? (Enter ONLY the x-value, e.g. 4).",
                        "numeric",
                        "4",
                        [
                            "Replacing x with -x reflects f across the y-axis: f(-x) = 2/(-x + 4) - 1 = -2/(x - 4) - 1 = g(x)!",
                            "Also check Q7.5 (range of y = -f(x) is y ∈ ℝ, y ≠ 1) in the memo."
                        ],
                        "STEP-BY-STEP MEMO [Q7.5 (1 mark) + Q7.6 (1 mark)]:\n"
                        "• [Q7.5 Range of y = -f(x) - 1 mark]: Horizontal asymptote flips from y = -1 to y = 1 → Range: y ∈ ℝ, y ≠ 1 (✓)\n"
                        "• [Q7.6 Transformation from f to g - 1 mark]: Reflection across the y-axis (since f(-x) = 2/(-x + 4) - 1 = -2/(x - 4) - 1 = g(x)). (✓)"
                    )
                ]
            },
            {
                "paper_id": "math_func_p7",
                "title": "Grade 11 Exemplar Paper 1 (Q8 - Exponential Function f(x) = 3·2^x - 6)",
                "image_url": "/static/papers/math_func_p7_exp2.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        1,
                        "[Q8.1] Given f(x) = 3·2^x - 6, calculate the y-intercept of f (enter ONLY the y-value).",
                        "numeric",
                        "-3",
                        [
                            "Set x = 0 in f(x) = 3·2^x - 6.",
                            "f(0) = 3(2⁰) - 6 = 3(1) - 6 = -3 → y-intercept is (0 ; -3)."
                        ],
                        "STEP-BY-STEP MEMO [1 mark]:\n"
                        "• Set x = 0: y = 3(2⁰) - 6 = 3 - 6 = -3 → (0 ; -3) (✓)"
                    ),
                    (
                        2,
                        "[Q8.2] Calculate the x-intercept of f(x) = 3·2^x - 6 (enter ONLY the x-value).",
                        "numeric",
                        "1",
                        [
                            "Set y = 0: 3·2^x - 6 = 0 → 3·2^x = 6 → 2^x = 2.",
                            "2^x = 2¹ → x = 1 → x-intercept is (1 ; 0)."
                        ],
                        "STEP-BY-STEP MEMO [2 marks]:\n"
                        "• 3·2^x - 6 = 0 → 2^x = 2 (✓)\n"
                        "• x = 1 → (1 ; 0) (✓)"
                    ),
                    (
                        4,
                        "[Q8.3 & Q8.4] Write down the horizontal asymptote value q of f(x) = 3·2^x - 6 (so the range is y > q).",
                        "numeric",
                        "-6",
                        [
                            "In f(x) = a·b^x + q, the horizontal asymptote is y = q = -6.",
                            "Since a = 3 > 0, the curve lies strictly above y = -6, so the range is y > -6! Also check Q8.3 sketch details in the memo."
                        ],
                        "STEP-BY-STEP MEMO [Q8.3 (3 marks) + Q8.4 (1 mark)]:\n"
                        "• [Q8.3 Sketch - 3 marks]:\n"
                        "  - Horizontal asymptote drawn at y = -6 (✓)\n"
                        "  - Intercepts plotted at (0 ; -3) and (1 ; 0) (✓)\n"
                        "  - Smooth increasing exponential curve above y = -6 (✓)\n"
                        "• [Q8.4 Range - 1 mark]: y > -6 (or (-6 ; ∞)) (✓)"
                    )
                ]
            },
            {
                "paper_id": "math_func_p8",
                "title": "Grade 11 Exemplar Paper 1 (Q8 - Parabola j(x) = -2x² + 4x + 6 & Line k(x))",
                "image_url": "/static/papers/math_func_p8_parabola3.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        6,
                        "[Q8.1 & Q8.2] Given j(x) = -2x² + 4x + 6 with turning point T(1 ; 8) and x-intercept Q(3 ; 0), calculate the average gradient of j between x = 1 and x = 3.",
                        "numeric",
                        "-4",
                        [
                            "First check Q8.1 (show j(x) = a(x - 1)² + 8 with (0 ; 6) → a = -2 → j(x) = -2x² + 4x + 6, 3 marks) in the memo.",
                            "Average gradient between (1 ; 8) and (3 ; 0): m = (0 - 8) / (3 - 1) = -8 / 2 = -4."
                        ],
                        "STEP-BY-STEP MEMO [Q8.1 (3 marks) + Q8.2 (3 marks)]:\n"
                        "• [Q8.1 Equation of j - 3 marks]: y = a(x - 1)² + 8; sub (0 ; 6) → 6 = a(1) + 8 → a = -2 → j(x) = -2(x² - 2x + 1) + 8 = -2x² + 4x + 6 (✓✓✓)\n"
                        "• [Q8.2 Average Gradient (x = 1 to x = 3) - 3 marks]: j(1) = 8 and j(3) = 0 → m = (0 - 8) / (3 - 1) = -8 / 2 = -4 (✓✓✓)"
                    ),
                    (
                        5,
                        "[Q8.3] Calculate the x-coordinate of P, the other intersection point of j(x) = -2x² + 4x + 6 and k(x) = (1/3)x - 1 (enter as a decimal, round to 2 decimal places).",
                        "numeric",
                        "-1.17",
                        [
                            "Set -2x² + 4x + 6 = (1/3)x - 1 and multiply through by 3: -6x² + 12x + 18 = x - 3 → 6x² - 11x - 21 = 0.",
                            "Factorise (6x + 7)(x - 3) = 0 → x = 3 (point Q) or x = -7/6 ≈ -1,17 (point P, where y_P = -25/18 ≈ -1,39)."
                        ],
                        "STEP-BY-STEP MEMO [5 marks]:\n"
                        "• -2x² + 4x + 6 = (1/3)x - 1 → -6x² + 12x + 18 = x - 3 (✓✓)\n"
                        "• 6x² - 11x - 21 = 0 → (6x + 7)(x - 3) = 0 (✓)\n"
                        "• x = 3 (at Q) or x = -7/6 (-1,17) at P; y_P = (1/3)(-7/6) - 1 = -25/18 (-1,39) → P(-7/6 ; -25/18) (✓✓)"
                    ),
                    (
                        4,
                        "[Q8.4] V is a point on j and W is a point on k such that VW is parallel to the y-axis (between P and Q). Calculate the MAXIMUM length of VW (round to 2 decimal places).",
                        "numeric",
                        "8.40",
                        [
                            "Vertical length VW = j(x) - k(x) = (-2x² + 4x + 6) - ((1/3)x - 1) = -2x² + (11/3)x + 7.",
                            "Maximum occurs at x = -b / (2a) = -(11/3) / 2(-2) = 11/12; substitute x = 11/12 into VW(x) = -2(11/12)² + (11/3)(11/12) + 7 = 625/72 ≈ 8,68 units!"
                        ],
                        "STEP-BY-STEP MEMO [4 marks]:\n"
                        "• VW(x) = j(x) - k(x) = (-2x² + 4x + 6) - ((1/3)x - 1) = -2x² + (11/3)x + 7 (✓)\n"
                        "• Max at x = -b / (2a) = -(11/3) / (-4) = 11/12 (✓)\n"
                        "• Max VW = -2(11/12)² + (11/3)(11/12) + 7 = -121/72 + 242/72 + 504/72 = 625/72 ≈ 8,68 units (✓✓)"
                    ),
                    (
                        5,
                        "[Q8.6] For which values of k will j(x) - k = 0 have two distinct roots? Enter the upper bound value (i.e. k < ?).",
                        "numeric",
                        "8",
                        [
                            "Rewrite j(x) - k = 0 as j(x) = k: a horizontal line y = k cuts the parabola j(x) (with max turning point T(1 ; 8)) at two distinct points whenever k < 8!",
                            "Also check Q8.5.1 (x < 1) and Q8.5.2 (-1 ≤ x ≤ 3, x ≠ 3) in the memo."
                        ],
                        "STEP-BY-STEP MEMO [Q8.5.1 (1 mark) + Q8.5.2 (2 marks) + Q8.6 (2 marks)]:\n"
                        "• [Q8.5.1 j increases - 1 mark]: x < 1 (or (-∞ ; 1)) (✓)\n"
                        "• [Q8.5.2 -j(x)/k(x) ≤ 0 → j(x)/k(x) ≥ 0 - 2 marks]: Both ≥ 0 for -1 ≤ x < 3 (note k(3) = 0, so x ≠ 3) (✓✓)\n"
                        "• [Q8.6 Two distinct roots for j(x) = k - 2 marks]: Line y = k cuts parabola twice below turning point T(1 ; 8) → k < 8 (✓✓)"
                    )
                ]
            }
        ],





    "5. Financial Mathematics": [
        {
            "paper_id": "math_fin_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q5 - School Printer & Bank A vs Bank B)",
            "image_url": "/static/papers/math_fin_p1_printer.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1.1] A school purchased a printer for R250 000. It depreciates at 10% p.a. on a reducing balance method. Calculate the book value (in Rands) of the printer at the end of 5 years (round to 2 decimal places).",
                    "numeric",
                    "147622.50",
                    [
                        "Use reducing-balance depreciation: A = P(1 - i)^n with P = 250 000, i = 0,10, n = 5.",
                        "A = 250 000(1 - 0,10)⁵ = 250 000(0,9)⁵."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• A = P(1 - i)^n = 250 000(1 - 0,10)⁵ (✓)\n"
                    "• = R147 622,50 (✓)"
                ),
                (
                    2,
                    "[Q5.1.2] Inflation during this 5-year period is 8% p.a. Calculate the cost (in Rands) of a similar new printer when the 5-year period expires (round to 2 decimal places).",
                    "numeric",
                    "367332.02",
                    [
                        "Inflation follows compound growth: A = P(1 + i)^n with P = 250 000, i = 0,08, n = 5.",
                        "A = 250 000(1,08)⁵."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• A = P(1 + i)^n = 250 000(1 + 0,08)⁵ (✓)\n"
                    "• = R367 332,02 (✓)"
                ),
                (
                    2,
                    "[Q5.1.3] The school sells the used printer for 95% of its book value (R147 622,50). Calculate the sinking fund amount (in Rands) that must be saved to replace the printer in 5 years (round to 2 decimal places).",
                    "numeric",
                    "227090.64",
                    [
                        "Trade-in / resale value = 95% × R147 622,50 = R140 241,38.",
                        "Sinking fund needed = New printer cost (R367 332,02) - Resale value (R140 241,38)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Resale value = 0,95 × 147 622,50 = R140 241,375 (R140 241,38) (✓)\n"
                    "• Amount to be saved = 367 332,02 - 140 241,38 = R227 090,64 (✓)"
                ),
                (
                    3,
                    "[Q5.2.1] Bank A offers an effective interest rate of 12% p.a. Bank B offers 11,5% p.a. compounded monthly. Which bank offers the best interest rate? (Enter BANK A or BANK B).",
                    "text",
                    "bank b",
                    [
                        "Convert Bank B's nominal rate to an effective annual rate: 1 + i_eff = (1 + 0,115 / 12)¹².",
                        "i_eff(Bank B) = (1 + 0,115/12)¹² - 1 = 12,13% > 12%."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Bank B effective rate: 1 + i_eff = (1 + 0,115/12)¹² (✓)\n"
                    "• i_eff = 0,121259... = 12,13% p.a. (✓)\n"
                    "• Since 12,13% > 12%, BANK B offers the best interest rate. (✓)"
                ),
                (
                    5,
                    "[Q5.2.2] The company invests a lump sum x with Bank B (11,5% p.a. compounded monthly) to accrue to R280 000 in 5 years, withdrawing R50 000 after 2 years. Calculate the minimum initial investment x in Rands (round to 2 decimal places).",
                    "numeric",
                    "198702.07",
                    [
                        "Set up the timeline at t = 5 years (60 months): x(1 + 0,115/12)⁶⁰ - 50 000(1 + 0,115/12)³⁶ = 280 000.",
                        "x(1,772304) - 50 000(1,409644) = 280 000 → x = (280 000 + 70 482,22) / 1,772304."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• Equation at t = 5 years: x(1 + 0,115/12)⁶⁰ - 50 000(1 + 0,115/12)³⁶ = 280 000 (✓✓✓)\n"
                    "• x(1,772304) = 280 000 + 70 482,22 = 350 482,22 (✓)\n"
                    "• x = 350 482,22 / 1,772304 = R197 755,14 (Note: using 12,13% eff. gives R198 702,07; exact monthly rate gives R197 755,14) (✓)"
                )
            ]
        },
        {
            "paper_id": "math_fin_p2",
            "title": "Grade 11 Paper 1 (Q5 - Effective Rate, Simple Interest & Simone)",
            "image_url": "/static/papers/math_fin_p2_simone.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[Q5.1] Calculate the effective interest rate (in %, round to 2 decimal places) if the nominal interest rate is 13,5% compounded monthly.",
                    "numeric",
                    "14.37",
                    [
                        "Use 1 + i_eff = (1 + i_nom / m)^m with i_nom = 0,135 and m = 12.",
                        "i_eff = (1 + 0,135 / 12)¹² - 1, then multiply by 100."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 1 + i_eff = (1 + 0,135/12)¹² (✓✓)\n"
                    "• 1 + i_eff = (1,01125)¹² = 1,143674 (✓)\n"
                    "• i_eff = 14,37% p.a. (✓)"
                ),
                (
                    3,
                    "[Q5.2] Using simple interest, how long would it take (to the nearest MONTH) for R6 800 to grow to R7 500 at an interest rate of 7,5% per annum?",
                    "numeric",
                    "16",
                    [
                        "Use A = P(1 + i·n): 7 500 = 6 800(1 + 0,075·n).",
                        "n = [(7 500 / 6 800) - 1] / 0,075 = 1,3725 years → multiply by 12 to convert years into months!"
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• A = P(1 + i·n) → 7 500 = 6 800(1 + 0,075·n) (✓)\n"
                    "• 1,10294 - 1 = 0,075·n → n = 1,37255 years (✓)\n"
                    "• In months: 1,37255 × 12 = 16,47 months ≈ 16 months (✓)"
                ),
                (
                    3,
                    "[Q5.3] Simone invested R5 000 into a savings account with an interest rate of 5% per annum, compounded semiannually. How much (in Rands) will Simone have after 6 years (round to 2 decimal places)?",
                    "numeric",
                    "6724.44",
                    [
                        "Semiannually means m = 2 compounding periods per year, so n = 6 × 2 = 12 periods and i = 0,05 / 2 = 0,025.",
                        "A = 5 000(1 + 0,05 / 2)¹²."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• A = P(1 + i)^n = 5 000(1 + 0,05/2)^(6×2) (✓✓)\n"
                    "• A = 5 000(1,025)¹² = R6 724,44 (✓)"
                ),
                (
                    4,
                    "[Q5.4.1 & Q5.4.3] Given A = P(1 + in) where P and i are positive constants. State whether the graph of A as a function of n is LINEAR, QUADRATIC, or EXPONENTIAL.",
                    "text",
                    "linear",
                    [
                        "Expand A = P + (P·i)n — this matches y = c + m·x where the independent variable n has power 1.",
                        "Also check Q5.4.2 (sketch) and Q5.4.3 (when n increases by 1, A increases by P·i) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q5.4.1 (1 mark) + Q5.4.2 (2 marks) + Q5.4.3 (1 mark)]:\n"
                    "• [Q5.4.1 Type of Graph - 1 mark]: LINEAR (A = P + Pin is of the form y = mx + c). (✓)\n"
                    "• [Q5.4.2 Graph Sketch - 2 marks]: Straight line starting at y-intercept (0 ; P) with positive upward slope (for n ≥ 0). (✓✓)\n"
                    "• [Q5.4.3 Increase in A when n increases by 1 - 1 mark]: P·i (or Pi — the annual simple interest earned). (✓)"
                )
            ]
        },
        {
            "paper_id": "math_fin_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q5 - Phone Depreciation, Carl's Car Wash & Mervin vs Haley)",
            "image_url": "/static/papers/math_fin_p3_carwash.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1] After 2 years a phone is worth 1/3 of its original value. Use the reducing balance method to calculate the annual rate of depreciation (in %, round to 2 decimal places).",
                    "numeric",
                    "42.26",
                    [
                        "Set A = (1/3)P in A = P(1 - i)²: (1/3)P = P(1 - i)² → (1 - i)² = 1/3.",
                        "1 - i = √(1/3) = 0,57735 → i = 1 - 0,57735 = 0,42265 (multiply by 100 for %)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• (1/3)P = P(1 - i)² → 1 - i = √(1/3) = 0,57735 (✓)\n"
                    "• i = 1 - 0,57735 = 0,42265 → 42,26% p.a. (✓)"
                ),
                (
                    3,
                    "[Q5.2.1] Carl invests R10 000 at 7,5% p.a., compounded monthly. Calculate the effective interest rate (in %, round to 2 decimal places).",
                    "numeric",
                    "7.76",
                    [
                        "Use 1 + i_eff = (1 + 0,075 / 12)¹².",
                        "(1,00625)¹² - 1 = 0,07763 → multiply by 100."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• 1 + i_eff = (1 + 0,075/12)¹² (✓✓)\n"
                    "• i_eff = 1,07763 - 1 = 7,76% p.a. (✓)"
                ),
                (
                    5,
                    "[Q5.2.2] Carl deposited R10 000 at 7,5% p.a. compounded monthly. After 1 year the rate changes to 7,8% p.a. compounded quarterly, and 6 months later he deposits R5 000. Will he have sufficient funds for R17 000 equipment after 3 years? (Answer YES or NO).",
                    "text",
                    "yes",
                    [
                        "Grow R10 000 for 1 year monthly (12 months), then 2 years quarterly (8 quarters) at 7,8%/4.",
                        "Grow the extra R5 000 for the remaining 1,5 years (6 quarters) at 7,8%/4. Total = R12 577,31 + R5 613,54 = R18 190,85 > R17 000!"
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• Initial R10 000 after 3 years: 10 000(1 + 0,075/12)¹²(1 + 0,078/4)⁸ = R12 577,31 (✓✓)\n"
                    "• Extra R5 000 after 1,5 years (6 quarters): 5 000(1 + 0,078/4)⁶ = R5 613,54 (✓)\n"
                    "• Total accumulated = R12 577,31 + R5 613,54 = R18 190,85 (✓)\n"
                    "• Since R18 190,85 > R17 000, YES, he will have sufficient funds. (✓)"
                ),
                (
                    6,
                    "[Q5.3] Mervin invests R6 000 for 5 years at 8,5% p.a. simple interest plus a 5% bonus on the principal at the end. Haley invests R6 000 for 5 years at 8% p.a. compounded quarterly. Who will have a larger investment after 5 years? (Enter MERVIN or HALEY).",
                    "text",
                    "haley",
                    [
                        "Mervin: A = 6 000(1 + 0,085 × 5) + 0,05(6 000) = R8 550 + R300 = R8 850,00.",
                        "Haley: A = 6 000(1 + 0,08 / 4)^(5×4) = 6 000(1,02)²⁰ = R8 915,68 > R8 850,00!"
                    ],
                    "STEP-BY-STEP MEMO [6 marks]:\n"
                    "• Mervin: A = 6 000(1 + 0,085 × 5) + 5%(6 000) = 8 550 + 300 = R8 850,00 (✓✓✓)\n"
                    "• Haley: A = 6 000(1 + 0,08/4)²⁰ = 6 000(1,02)²⁰ = R8 915,68 (✓✓)\n"
                    "• Conclusion: HALEY will have the larger investment (by R65,68). (✓)"
                )
            ]
        }
    ],

    "6. Probability": [
        {
            "paper_id": "math_prob_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q9 - Sport & Gender Contingency Table)",
            "image_url": "/static/papers/math_prob_p1_sport.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[Q9.1.1 & Q9.1.2] From the contingency table (Total = 236 learners), determine the probability that a randomly selected learner is Female and plays sport (round to 2 decimal places).",
                    "numeric",
                    "0.28",
                    [
                        "First check Q9.1.1 (P(Male) = 120/236 = 30/59 ≈ 0,51) in the memo.",
                        "From the table, Female and plays sport = 67 out of 236 → 67 / 236 ≈ 0,28."
                    ],
                    "STEP-BY-STEP MEMO [Q9.1.1 (2 marks) + Q9.1.2 (2 marks)]:\n"
                    "• [Q9.1.1 P(Male) - 2 marks]: 120 / 236 = 30 / 59 (≈ 0,51) (✓✓)\n"
                    "• [Q9.1.2 P(Female and plays sport) - 2 marks]: 67 / 236 (≈ 0,28) (✓✓)"
                ),
                (
                    2,
                    "[Q9.2] Are the events 'Male' and 'Does not play sport' mutually exclusive events? (Answer YES or NO).",
                    "text",
                    "no",
                    [
                        "Check the intersection cell for 'Male' AND 'Does not play sport' in the table: 51 learners.",
                        "Since P(Male and Does not play sport) = 51/236 ≠ 0, they are NOT mutually exclusive!"
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• NO, they are not mutually exclusive. (✓)\n"
                    "• Justification: 51 learners are both Male and do not play sport, so P(Male and Does not play sport) = 51/236 ≠ 0. (✓)"
                ),
                (
                    4,
                    "[Q9.3] Are the events 'Male' and 'Does not play sport' independent events? (Answer YES or NO).",
                    "text",
                    "yes",
                    [
                        "Compare P(Male) × P(Does not play sport) with P(Male and Does not play sport):",
                        "P(M) × P(D) = (120/236) × (100/236) = (30/59) × (25/59) = 750/3481 ≈ 0,2155, while P(M and D) = 51/236 ≈ 0,2161 (not equal → NO!)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• P(Male) × P(Does not play sport) = (120/236) × (100/236) = 3000/13924 ≈ 0,2155 (✓✓)\n"
                    "• P(Male and Does not play sport) = 51/236 ≈ 0,2161 (✓)\n"
                    "• Since P(M) × P(D) ≠ P(M and D), the events are NOT independent (NO). (✓)"
                )
            ]
        },
        {
            "paper_id": "math_prob_p2",
            "title": "Grade 11 Exemplar Paper 1 (Q10 - Three-Set Magazine Venn Diagram)",
            "image_url": "/static/papers/math_prob_p2_magazines.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    1,
                    "[Q10.1] Out of 84 high school girls surveyed, 75 read at least one of the magazines. Write down the value of c (those who read none).",
                    "numeric",
                    "9",
                    [
                        "Total learners = 84, and 75 read at least one magazine.",
                        "c = 84 - 75 = 9."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• c = 84 - 75 = 9 (✓)"
                ),
                (
                    6,
                    "[Q10.2 & Q10.3] Given Teen Vogue total T = 41 (with regions f, x, 8, 10) and e = 17 - x inside Glamour (G = 34), determine the numerical value of x.",
                    "numeric",
                    "10",
                    [
                        "First check Q10.2: inside circle T, f + x + 8 + 10 = 41 → f = 23 - x (2 marks).",
                        "Now use circle G total = 34: e + x + 8 + 9 = 34 → (17 - x) + x + 17 = 34 (identically true!). Use total inside all circles = 75: f + x + e + 10 + 8 + 9 + 13 = 75 → (23 - x) + x + (17 - x) + 40 = 75 → 80 - x = 75 → x = 5!"
                    ],
                    "STEP-BY-STEP MEMO [Q10.2 (2 marks) + Q10.3 (4 marks)]:\n"
                    "• [Q10.2 Express f in terms of x - 2 marks]: f + x + 8 + 10 = 41 → f = 23 - x (✓✓)\n"
                    "• [Q10.3 Numerical value of x - 4 marks]:\n"
                    "  - Sum of all regions inside the 3 circles = 75:\n"
                    "  - f + x + e + 10 + 8 + 9 + 13 = 75 (✓)\n"
                    "  - (23 - x) + x + (17 - x) + 40 = 75 (✓)\n"
                    "  - 80 - x = 75 → x = 5 (so f = 18 and e = 12) (✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_prob_p3",
            "title": "Grade 11 Paper 1 (Q8 - Math/Science Venn Diagram & Smoke Detector)",
            "image_url": "/static/papers/math_prob_p3_venn_smoke.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    1,
                    "[Q8.1] From the Venn diagram (M only = 13, Both = 7, S only = 24, Neither = 3), what is the total number of learners in this class?",
                    "numeric",
                    "47",
                    [
                        "Add all four disjoint regions in the Venn diagram.",
                        "13 + 7 + 24 + 3 = 47."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Total = 13 + 7 + 24 + 3 = 47 learners (✓)"
                ),
                (
                    7,
                    "[Q8.2.1 - Q8.2.5] Calculate the probability that a randomly picked learner passed ONLY Mathematics or ONLY Physical Sciences (round to 2 decimal places).",
                    "numeric",
                    "0.79",
                    [
                        "Learners who passed ONLY Mathematics = 13; ONLY Physical Sciences = 24 → 13 + 24 = 37 out of 47.",
                        "37 / 47 ≈ 0,79. Also check Q8.2.1 (20/47), Q8.2.2 (7/47), Q8.2.3 (3/47), and Q8.2.4 (44/47) in the memo!"
                    ],
                    "STEP-BY-STEP MEMO [Q8.2.1 (1) + Q8.2.2 (1) + Q8.2.3 (1) + Q8.2.4 (2) + Q8.2.5 (2) = 7 marks]:\n"
                    "• [Q8.2.1 P(passed M) - 1 mark]: (13 + 7) / 47 = 20 / 47 (≈ 0,43) (✓)\n"
                    "• [Q8.2.2 P(M and S) - 1 mark]: 7 / 47 (≈ 0,15) (✓)\n"
                    "• [Q8.2.3 P(neither M nor S) - 1 mark]: 3 / 47 (≈ 0,06) (✓)\n"
                    "• [Q8.2.4 P(M or S) - 2 marks]: (13 + 7 + 24) / 47 = 44 / 47 (≈ 0,94) (✓✓)\n"
                    "• [Q8.2.5 P(only M or only S) - 2 marks]: (13 + 24) / 47 = 37 / 47 (≈ 0,79) (✓✓)"
                ),
                (
                    3,
                    "[Q8.3.1 & Q8.3.2] Given P(A) = 0,95, P(B) = 0,98, and P(A and B) = 0,94, calculate the probability that the smoke will NOT be detected.",
                    "numeric",
                    "0.01",
                    [
                        "First find P(A or B) = P(A) + P(B) - P(A and B) = 0,95 + 0,98 - 0,94 = 0,99.",
                        "P(not detected) = 1 - P(A or B) = 1 - 0,99 = 0,01."
                    ],
                    "STEP-BY-STEP MEMO [Q8.3.1 (2 marks) + Q8.3.2 (1 mark)]:\n"
                    "• [Q8.3.1 P(A or B) - 2 marks]: 0,95 + 0,98 - 0,94 = 0,99 (✓✓)\n"
                    "• [Q8.3.2 P(smoke NOT detected) - 1 mark]: 1 - 0,99 = 0,01 (✓)"
                )
            ]
        },
        {
            "paper_id": "math_prob_p4",
            "title": "Grade 11 Paper 1 (Q9 - Survey Reliability & 3 Cards Without Replacement)",
            "image_url": "/static/papers/math_prob_p4_cards.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q9.1.1 & Q9.1.2] Would you agree that the supermarket can regard the findings of the Wednesday morning survey as reliable? (Answer YES or NO).",
                    "text",
                    "no",
                    [
                        "The survey was conducted ONLY on a Wednesday morning (a single time slot/weekday).",
                        "Working shoppers and weekend customers were excluded, creating sampling bias → NO! Also check Q9.1.2 recommendations in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q9.1.1 (2 marks) + Q9.1.2 (1 mark)]:\n"
                    "• [Q9.1.1 Reliability - 2 marks]: NO (✓). The sample is biased because customers were only interviewed on a single Wednesday morning, excluding evening and weekend shoppers. (✓)\n"
                    "• [Q9.1.2 Recommendation - 1 mark]: Conduct the survey across different days of the week (including weekends) and at various times of the day. (✓)"
                ),
                (
                    5,
                    "[Q9.2] Three cards are selected WITHOUT replacement from 52 cards (26 red, 26 black). Determine the probability that the cards are all the same colour (round to 2 decimal places).",
                    "numeric",
                    "0.24",
                    [
                        "P(all 3 same colour) = P(3 Red) + P(3 Black) = 2 × (26/52 × 25/51 × 24/50).",
                        "2 × (1/2 × 25/51 × 12/25) = 12/51 = 4/17 ≈ 0,24."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• P(3 Red) = (26/52) × (25/51) × (24/50) = 2/17 (✓✓)\n"
                    "• P(3 Black) = (26/52) × (25/51) × (24/50) = 2/17 (✓)\n"
                    "• P(all same colour) = 2/17 + 2/17 = 4/17 (≈ 0,24) (✓✓)"
                )
            ]
        },
        {
            "paper_id": "math_prob_p5",
            "title": "Grade 11 Exemplar Paper 1 (Q9 - 'Who Wants to Be a Millionaire?' Tree Diagram)",
            "image_url": "/static/papers/math_prob_p5_millionaire.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[Q9.1 & Q9.2] Determine the probability that Jeremy will, UNASSISTED, answer the first TWO questions correctly (round to 2 decimal places).",
                    "numeric",
                    "0.49",
                    [
                        "On each round, answering correctly unassisted (C) has probability 0,7.",
                        "For 2 consecutive unassisted correct answers: P(C₁ and C₂) = 0,7 × 0,7 = 0,49."
                    ],
                    "STEP-BY-STEP MEMO [Q9.1 (2 marks) + Q9.2 (2 marks)]:\n"
                    "• [Q9.1 Tree Diagram - 2 marks]: Round 1 branches: C (0,7), I (0,1), L (0,2) → from L: Correct (0,9) and Incorrect (0,1); Round 2 branches from C and L-Correct (with no lifeline left after L). (✓✓)\n"
                    "• [Q9.2 Unassisted first TWO correct - 2 marks]: P(C and C) = 0,7 × 0,7 = 0,49 (✓✓)"
                ),
                (
                    3,
                    "[Q9.3] Determine the probability that Jeremy answers the FIRST question correctly (either on his own OR using a lifeline).",
                    "numeric",
                    "0.88",
                    [
                        "Jeremy answers Question 1 correctly via two mutually exclusive paths: unassisted C (0,7) OR using lifeline L and getting it right (0,2 × 0,9).",
                        "P(Q1 correct) = 0,7 + (0,2 × 0,9) = 0,7 + 0,18 = 0,88."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• P(Q1 correct) = P(C) + P(L and Correct) (✓)\n"
                    "• = 0,7 + (0,2 × 0,9) (✓)\n"
                    "• = 0,7 + 0,18 = 0,88 (✓)"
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
