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
