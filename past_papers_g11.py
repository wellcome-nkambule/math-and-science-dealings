# past_papers_g11.py

EXAM_PAPERS_P1 = {
    "1. Vectors in Two Dimensions": [
        {
            "paper_id": "vec_p1",
            "title": "Grade 11 Exemplar Paper 1 (Q2 - Three Forces)",
            "image_url": "/static/papers/vec_p1_three_forces.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] Define the term 'resultant of a vector'.",
                    "text",
                    "single vector",
                    [
                        "Think about replacing two or more vectors with one vector.",
                        "It produces the exact same effect as all the original vectors acting together."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The resultant of a vector is the single vector that has the same effect as two or more vectors acting together. (✓✓)\n"
                    "• Exam Tip: Always include the keywords 'single vector' and 'same effect' to earn full marks."
                ),
                (
                    4,
                    "[Q2.2] Calculate the magnitude of the resultant VERTICAL force (Ry) in N (round to 2 decimal places).",
                    "numeric",
                    "128.08",
                    [
                        "Choose upwards and to the right as positive (+).",
                        "Resolve T (250 N at 45°) and F (150 N at 20°) into horizontal (cos) and vertical (sin) components, then subtract w = 100 N."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "Let right (+) and upwards (+) be positive:\n\n"
                    "1. Horizontal components (Rx):\n"
                    "   • Tx = +250·cos(45°) = +176,78 N\n"
                    "   • Fx = -150·cos(20°) = -140,95 N\n"
                    "   • wx = 0 N\n"
                    "   • Rx = 176,78 - 140,95 = 35,83 N to the right (✓✓)\n\n"
                    "2. Vertical components (Ry):\n"
                    "   • Ty = +250·sin(45°) = +176,78 N\n"
                    "   • Fy = +150·sin(20°) = +51,30 N\n"
                    "   • wy = -100 N (acts straight down)\n"
                    "   • Ry = 176,78 + 51,30 - 100 = 128,08 N upwards (✓✓)"
                ),
                (
                    5,
                    "[Q2.3] Determine the magnitude of the resultant force acting on the object in N (round to 2 decimal places).",
                    "numeric",
                    "133.00",
                    [
                        "Use Pythagoras: R = √(Rx² + Ry²).",
                        "Substitute Rx = 35,83 N and Ry = 128,08 N."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "1. Magnitude using Pythagoras:\n"
                    "   • R = √(Rx² + Ry²) (✓)\n"
                    "   • R = √(35,83² + 128,08²) (✓)\n"
                    "   • R = √(1283,79 + 16404,49) = √17688,28 = 133,00 N (✓)\n\n"
                    "2. Direction (angle θ above the positive x-axis):\n"
                    "   • tan(θ) = |Ry| / |Rx| = 128,08 / 35,83 = 3,5747 (✓)\n"
                    "   • θ = tan⁻¹(3,5747) = 74,37° above the positive x-axis (or bearing 015,63°) (✓)"
                ),
                (
                    2,
                    "[Q2.4] Give the magnitude (in N) of the force that can balance the system (equilibrant).",
                    "numeric",
                    "133.00",
                    [
                        "The balancing force (equilibrant) has the exact same magnitude as the resultant force.",
                        "Its direction is 180° opposite to the resultant."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Magnitude: 133,00 N (equal in size to the resultant force R) (✓)\n"
                    "• Direction / Bearing: Opposite to R → 015,63° + 180° = 195,63° (or 74,37° below the negative x-axis) (✓)"
                )
            ]
        },
        {
            "paper_id": "vec_p2",
            "title": "Grade 11 Draft Paper 1 (Q2 - Bald Eagle)",
            "image_url": "/static/papers/vec_p2_eagle.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] What is the magnitude of the resultant force (in N) of the system?",
                    "numeric",
                    "0",
                    [
                        "Read the question carefully: 'The eagle is stationary on the rope.'",
                        "Any stationary object is in translational equilibrium (F_net = 0)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: 0 N (✓✓)\n"
                    "• Explanation: Because the eagle is stationary (at rest), all forces acting on it are balanced and the net/resultant force is zero."
                ),
                (
                    3,
                    "[Q2.3] Calculate the weight of the 5 kg eagle in N (use g = 9,8 m·s⁻²).",
                    "numeric",
                    "49",
                    [
                        "First check Q2.2 Free-Body Diagram: 3 forces act from a central dot (w downwards, F1 up-right, F2 up-left).",
                        "For Q2.3, use w = m·g with m = 5 kg and g = 9,8 m·s⁻²."
                    ],
                    "STEP-BY-STEP MEMO [Q2.2 + Q2.3]:\n"
                    "• [Q2.2 Free-Body Diagram - 3 marks]: Draw a dot representing the eagle with 3 arrows pointing away from the dot:\n"
                    "  1. Weight (w / Fg) pointing straight downwards (✓)\n"
                    "  2. Tension F1 pointing diagonally up and right (✓)\n"
                    "  3. Tension F2 pointing diagonally up and left (✓)\n\n"
                    "• [Q2.3 Weight Calculation - 3 marks]:\n"
                    "  w = m·g (✓)\n"
                    "  w = (5)(9,8) (✓)\n"
                    "  w = 49 N downwards (✓)"
                ),
                (
                    4,
                    "[Q2.4a] Calculate the magnitude of tension F1 (the rope at 30° to the right vertical pole) in N (round to 2 decimal places).",
                    "numeric",
                    "42.44",
                    [
                        "Notice the angles 60° and 30° are measured from the VERTICAL poles.",
                        "Horizontal equilibrium: F1·sin(30°) = F2·sin(60°). Vertical equilibrium: F1·cos(30°) + F2·cos(60°) = 49 N."
                    ],
                    "STEP-BY-STEP MEMO [Q2.4 - 4 marks total]:\n"
                    "1. Horizontal components balance (F_net,x = 0):\n"
                    "   • F1·sin(30°) = F2·sin(60°) (✓)\n"
                    "   • 0,5·F1 = 0,8660·F2 → F1 = 1,7321·F2\n\n"
                    "2. Vertical components balance (F_net,y = 0):\n"
                    "   • F1·cos(30°) + F2·cos(60°) = w = 49 N (✓)\n"
                    "   • Substitute F1 = 1,7321·F2:\n"
                    "     (1,7321·F2)(0,8660) + F2(0,5) = 49\n"
                    "     1,5·F2 + 0,5·F2 = 49 → 2·F2 = 49 → F2 = 24,50 N (✓)\n\n"
                    "3. Substitute back for F1:\n"
                    "   • F1 = 1,7321 × 24,50 = 42,44 N (✓)"
                ),
                (
                    2,
                    "[Q2.4b] Calculate the magnitude of tension F2 (the rope at 60° to the left vertical pole) in N (round to 2 decimal places).",
                    "numeric",
                    "24.50",
                    [
                        "Use F2 = F1·sin(30°) / sin(60°) or F2 = 49 × cos(60°).",
                        "Remember cos(60°) = 0,5."
                    ],
                    "STEP-BY-STEP MEMO:\n"
                    "• From F1·sin(30°) = F2·sin(60°):\n"
                    "  F2 = (42,44 × sin(30°)) / sin(60°) = 21,22 / 0,8660 = 24,50 N.\n"
                    "• Shortcut (because 30° + 60° = 90° right-angled triangle of forces):\n"
                    "  F2 = w·cos(60°) = 49 × 0,5 = 24,50 N."
                )
            ]
        },
        {
            "paper_id": "vec_p3",
            "title": "Grade 11 Paper 1 (Q2 - Boy Pulling Sled)",
            "image_url": "/static/papers/vec_p3_sled.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] Define the term 'resultant force'.",
                    "text",
                    "single force",
                    [
                        "Replace all forces acting on the sled with one single force.",
                        "It produces the same effect as all the original forces acting together."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The resultant force is the single force that has the same effect as two or more forces acting together. (✓✓)"
                ),
                (
                    2,
                    "[Q2.3.1] Calculate the horizontal component of the 120 N tension in the rope (at 60° to the horizontal) in N.",
                    "numeric",
                    "60",
                    [
                        "First note Q2.2 Free-Body Diagram (4 marks): Weight (w) down, Normal (N) up, Friction (fk) right, Tension (T) up-left at 60°.",
                        "For Q2.3.1, use Tx = T·cos(60°)."
                    ],
                    "STEP-BY-STEP MEMO [Q2.2 + Q2.3.1]:\n"
                    "• [Q2.2 Free-Body Diagram - 4 marks]: Draw a dot with 4 arrows pointing away:\n"
                    "  1. Weight (w / Fg) straight down (✓)\n"
                    "  2. Normal force (N / FN) straight up (✓)\n"
                    "  3. Kinetic friction (fk) to the right (opposing motion) (✓)\n"
                    "  4. Tension (T / FA) diagonally up and to the left at 60° (✓)\n\n"
                    "• [Q2.3.1 Horizontal Component - 2 marks]:\n"
                    "  Tx = T·cos(θ) = 120 × cos(60°) (✓)\n"
                    "  Tx = 60 N (to the left) (✓)"
                ),
                (
                    1,
                    "[Q2.3.2] Calculate the vertical component of the 120 N tension in the rope in N (round to 2 decimal places).",
                    "numeric",
                    "103.92",
                    [
                        "Use Ty = T·sin(60°).",
                        "Ty = 120 × sin(60°)."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Ty = T·sin(θ) = 120 × sin(60°) = 103,92 N (upwards) (✓)"
                ),
                (
                    6,
                    "[Q2.4] While moving at 2,5 m·s⁻¹ to the left, the boy lets go of the rope. Calculate the magnitude of the acceleration (in m·s⁻²) of the 70 kg sled while stopped by kinetic friction (μk = 0,23).",
                    "numeric",
                    "2.25",
                    [
                        "Once the rope is released, Ty = 0, so Normal force N = m·g = 70 × 9,8 = 686 N.",
                        "Calculate fk = μk·N = 0,23 × 686, then apply F_net = m·a."
                    ],
                    "STEP-BY-STEP MEMO [6 marks]:\n"
                    "1. Find the new Normal force (since the boy let go, Ty = 0):\n"
                    "   • N = w = m·g = (70)(9,8) = 686 N (✓)\n\n"
                    "2. Calculate kinetic friction (fk):\n"
                    "   • fk = μk·N (✓)\n"
                    "   • fk = (0,23)(686) = 157,78 N to the right (✓)\n\n"
                    "3. Apply Newton's Second Law (take left as positive):\n"
                    "   • F_net = m·a (✓)\n"
                    "   • -157,78 = 70·a (✓)\n"
                    "   • a = -2,25 m·s⁻² → Magnitude = 2,25 m·s⁻² (to the right / opposite to motion) (✓)"
                )
            ]
        }
    ],

    "2. Newton's Laws & Gravitation": [
        {
            "paper_id": "newt_p1",
            "title": "Grade 11 Draft Paper 1 (Q3 - 4 kg & 7 kg Blocks on Pulley)",
            "image_url": "/static/papers/newt_p1_two_blocks_pulley.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1] State Newton's Second Law of motion in words.",
                    "text",
                    "net force",
                    [
                        "Relate net force, mass, and acceleration.",
                        "When a net force acts on an object, it accelerates in the direction of the net force..."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: When a resultant/net force acts on an object, the object will accelerate in the direction of the net force at an acceleration directly proportional to the net force and inversely proportional to the mass of the object. (✓✓)"
                ),
                (
                    3,
                    "[Q3.3] Calculate the magnitude of the tension T (in N) in the string that joins the two blocks together (round to 2 decimal places).",
                    "numeric",
                    "30.39",
                    [
                        "First check Q3.2 Free-Body Diagram for the 4 kg block (4 marks): Weight (w) straight down, Normal (N) perpendicular up-left, Tension (T) up the slope, Kinetic friction (fk) down the slope.",
                        "For Q3.3, apply F_net = m·a to the 7 kg block moving right: 51 - T - fk = m·a."
                    ],
                    "STEP-BY-STEP MEMO [Q3.2 + Q3.3]:\n"
                    "• [Q3.2 Free-Body Diagram for 4 kg block - 4 marks]:\n"
                    "  1. Weight (w / Fg) pointing straight downwards (✓)\n"
                    "  2. Normal force (N) perpendicular to the inclined surface, upwards (✓)\n"
                    "  3. Tension (T) parallel to the incline, pointing up the slope (✓)\n"
                    "  4. Kinetic friction (fk) parallel to the incline, pointing down the slope (opposing motion) (✓)\n\n"
                    "• [Q3.3 Tension Calculation - 3 marks]:\n"
                    "  Consider the 7 kg block (take right as positive):\n"
                    "  F_net = m·a (✓)\n"
                    "  F_applied - T - fk = m·a\n"
                    "  51 - T - 12 = (7)(1,23) (✓)\n"
                    "  39 - T = 8,61\n"
                    "  T = 39 - 8,61 = 30,39 N (✓)"
                ),
                (
                    2,
                    "[Q3.4] Calculate the magnitude of the net force (in N) acting on the 4 kg block (round to 2 decimal places).",
                    "numeric",
                    "4.92",
                    [
                        "Both blocks are joined by an inelastic string, so they share the same acceleration a = 1,23 m·s⁻².",
                        "Use F_net = m·a with m = 4 kg."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• F_net = m·a (✓)\n"
                    "• F_net = (4)(1,23) = 4,92 N (up the incline) (✓)"
                ),
                (
                    6,
                    "[Q3.5] Calculate the coefficient of kinetic friction (μk) between the 4 kg block and the 18° inclined surface (round to 2 decimal places).",
                    "numeric",
                    "0.36",
                    [
                        "Along the 18° incline (up-slope positive): T - Fg∥ - fk = F_net = 4,92 N, where Fg∥ = m·g·sin(18°).",
                        "Find Normal force N = m·g·cos(18°), then use μk = fk / N."
                    ],
                    "STEP-BY-STEP MEMO [6 marks]:\n"
                    "1. Find the parallel component of weight (Fg∥):\n"
                    "   • Fg∥ = m·g·sin(18°) = (4)(9,8)·sin(18°) = 12,11 N down the slope (✓)\n\n"
                    "2. Find kinetic friction (fk) using F_net = 4,92 N up the slope:\n"
                    "   • T - Fg∥ - fk = F_net (✓)\n"
                    "   • 30,39 - 12,11 - fk = 4,92 (✓)\n"
                    "   • fk = 18,28 - 4,92 = 13,36 N down the slope (✓)\n\n"
                    "3. Calculate Normal force (N) and μk:\n"
                    "   • N = Fg⊥ = m·g·cos(18°) = (4)(9,8)·cos(18°) = 37,28 N (✓)\n"
                    "   • fk = μk·N → 13,36 = μk(37,28)\n"
                    "   • μk = 13,36 / 37,28 = 0,36 (✓)"
                ),
                (
                    2,
                    "[Q3.6] Identify a Newton's Third Law action-reaction pair which acts on the 7 kg block.",
                    "text",
                    "earth",
                    [
                        "Remember: both forces in a Newton's Third Law pair must involve the EXACT SAME TWO OBJECTS.",
                        "Example: Earth pulling down on the 7 kg block vs. the 7 kg block pulling up on Earth."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Any ONE of the following pairs (✓✓):\n"
                    "  - The downward gravitational force of Earth on the 7 kg block AND the upward gravitational force of the 7 kg block on Earth.\n"
                    "  - The upward normal force of the horizontal surface on the 7 kg block AND the downward force of the 7 kg block on the surface.\n"
                    "  - The force of the string on the 7 kg block AND the force of the 7 kg block on the string."
                )
            ]
        },
        {
            "paper_id": "newt_p2",
            "title": "Grade 11 Draft Paper 1 (Q4 - Earth & Mars Gravitation)",
            "image_url": "/static/papers/newt_p2_earth_mars.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q4.1] State Newton's Law of Universal Gravitation in words.",
                    "text",
                    "product of their masses",
                    [
                        "Every body in the universe attracts every other body with a force...",
                        "State how the force depends on the product of their masses and the square of the distance between their centres."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Every body in the universe attracts every other body with a force that is directly proportional to the product of their masses and inversely proportional to the square of the distance between their centres. (✓✓)"
                ),
                (
                    4,
                    "[Q4.2] Calculate the force of attraction (in N) between Mars and Earth when their surfaces are 3,171 × 10¹¹ m apart (enter in scientific notation like 2.55e15).",
                    "numeric",
                    "2.55e15",
                    [
                        "CRITICAL TRAP: 3,171 × 10¹¹ m is the distance between their SURFACES. Add BOTH radii to get centre-to-centre distance r!",
                        "r = (3,171 × 10¹¹) + (6,38 × 10⁶) + (3,4 × 10⁶) = 3,1710978 × 10¹¹ m. Use F = G·M1·M2 / r²."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Calculate the centre-to-centre distance (r):\n"
                    "   • r = d_surfaces + R_Earth + R_Mars\n"
                    "   • r = (3,171 × 10¹¹) + (6,38 × 10⁶) + (3,4 × 10⁶) = 3,1710978 × 10¹¹ m (✓)\n\n"
                    "2. Apply Newton's Law of Universal Gravitation:\n"
                    "   • F = G·M1·M2 / r² (✓)\n"
                    "   • F = (6,67 × 10⁻¹¹)(5,98 × 10²⁴)(6,417 × 10²³) / (3,1710978 × 10¹¹)² (✓)\n"
                    "   • F = (2,5595 × 10³⁸) / (1,0056 × 10²³) = 2,55 × 10¹⁵ N (✓)"
                ),
                (
                    3,
                    "[Q4.3.1] Calculate the acceleration due to gravity (g) on the surface of Mars in m·s⁻² (round to 2 decimal places).",
                    "numeric",
                    "3.70",
                    [
                        "Use g = G·M / R² with M(Mars) = 6,417 × 10²³ kg and R(Mars) = 3,4 × 10⁶ m.",
                        "G = 6,67 × 10⁻¹¹ N·m²·kg⁻²."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• g = G·M / R² (✓)\n"
                    "• g = (6,67 × 10⁻¹¹)(6,417 × 10²³) / (3,4 × 10⁶)² (✓)\n"
                    "• g = (4,2801 × 10¹³) / (1,156 × 10¹³) = 3,70 m·s⁻² (✓)"
                ),
                (
                    3,
                    "[Q4.3.2] How does the gravitational acceleration change as the Perseverance rover gets closer to the surface of Mars? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "increases",
                    [
                        "Look at g = G·M / r²: as the rover descends, the distance r to the centre of Mars gets smaller.",
                        "Also check Q4.3.3 explanation (2 marks): g is inversely proportional to r² (g ∝ 1/r²)."
                    ],
                    "STEP-BY-STEP MEMO [Q4.3.2 + Q4.3.3]:\n"
                    "• [Q4.3.2 - 1 mark]: INCREASES (✓)\n"
                    "• [Q4.3.3 Explanation - 2 marks]:\n"
                    "  - Gravitational acceleration is inversely proportional to the square of the distance from the centre of Mars (g ∝ 1/r²). (✓)\n"
                    "  - As the rover gets closer to the surface, the distance (r) decreases, so the gravitational acceleration increases. (✓)"
                )
            ]
        },
        {
            "paper_id": "newt_p3",
            "title": "Grade 11 Paper 1 (Q3 - Friction Experiment Table)",
            "image_url": "/static/papers/newt_p3_friction_table.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.2] State the relationship between the kinetic frictional force (fk) and the normal force (N) as shown on the plotted graphs.",
                    "text",
                    "directly proportional",
                    [
                        "First note Q3.1 Graph (5 marks): Straight lines passing through the origin (0;0) with fk on the y-axis and N on the x-axis.",
                        "When N doubles from 2 N to 4 N, fk doubles from 0,84 N to 1,68 N."
                    ],
                    "STEP-BY-STEP MEMO [Q3.1 + Q3.2]:\n"
                    "• [Q3.1 Graph Drawing - 5 marks]:\n"
                    "  - Correct axis labels with units: Frictional force (N) on y-axis vs Normal force (N) on x-axis (✓)\n"
                    "  - Appropriate uniform scale on both axes (✓)\n"
                    "  - All 3 points accurately plotted for fs(max) and fk (✓✓)\n"
                    "  - Two straight lines of best fit passing through the origin (0;0), clearly labelled (✓)\n\n"
                    "• [Q3.2 Relationship - 2 marks]:\n"
                    "  - Kinetic frictional force (fk) is directly proportional to the normal force (N). (✓)\n"
                    "  - Explanation: The graph is a straight line passing through the origin (0;0) / the ratio fk/N is constant (0,42). (✓)"
                ),
                (
                    3,
                    "[Q3.3] Calculate the coefficient of static friction (μs) using the values for fs(max) from the table/graph.",
                    "numeric",
                    "0.6",
                    [
                        "The gradient of the fs(max) vs N graph equals μs = Δfs(max) / ΔN.",
                        "For example, using Reading 3: μs = 2,4 / 4."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• μs = gradient = Δfs(max) / ΔN (✓)\n"
                    "• μs = (2,4 - 0) / (4 - 0) = 2,4 / 4 (✓)\n"
                    "• μs = 0,6 (no unit) (✓)"
                ),
                (
                    2,
                    "[Q3.4] Explain why the gradient of the kinetic friction graph is less steep than the graph for maximum static friction.",
                    "text",
                    "smaller",
                    [
                        "The gradient of each graph represents the coefficient of friction (μk vs μs).",
                        "Compare the size of fk to fs(max) (or μk to μs) for the same normal force."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• For the same normal force, kinetic friction (fk) is always smaller than maximum static friction (fs,max) (or μk < μs). (✓)\n"
                    "• Since the gradient equals the coefficient of friction (μ = f/N), a smaller frictional force gives a smaller gradient (less steep line). (✓)"
                )
            ]
        },
        {
            "paper_id": "newt_p4",
            "title": "Grade 11 Paper 1 (Q4 - Pulley System & Cut String T1)",
            "image_url": "/static/papers/newt_p4_pulley_cut_string.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q4.1] State Newton's First Law of motion in words.",
                    "text",
                    "constant velocity",
                    [
                        "An object remains at rest or continues moving at a constant velocity...",
                        "...unless acted upon by a non-zero resultant/net force."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: A body will remain in its state of rest or motion at constant velocity unless a non-zero resultant/net force acts on it. (✓✓)"
                ),
                (
                    3,
                    "[Q4.3] Calculate the tension in string T2 (in N) before string T1 is cut (g = 9,8 m·s⁻²).",
                    "numeric",
                    "49",
                    [
                        "First check Q4.2 Free-Body Diagram for Block A (4 marks): Weight (w) down, Normal (N) perpendicular up-right, Tension T2 up the slope, Tension T1 down the slope.",
                        "Before T1 is cut, the 5 kg Block B hangs stationary in equilibrium, so T2 = w(B) = m·g."
                    ],
                    "STEP-BY-STEP MEMO [Q4.2 + Q4.3]:\n"
                    "• [Q4.2 Free-Body Diagram for Block A - 4 marks]:\n"
                    "  1. Weight (w / Fg) straight downwards (✓)\n"
                    "  2. Normal force (N) perpendicular to the 25° incline, upwards (✓)\n"
                    "  3. Tension T2 parallel to the incline, pointing up the slope (✓)\n"
                    "  4. Tension T1 parallel to the incline, pointing down the slope (✓)\n\n"
                    "• [Q4.3 Tension in T2 - 3 marks]:\n"
                    "  Block B (5 kg) is stationary (F_net = 0):\n"
                    "  T2 = w_B = m_B·g (✓)\n"
                    "  T2 = (5)(9,8) (✓)\n"
                    "  T2 = 49 N (✓)"
                ),
                (
                    3,
                    "[Q4.4.1] String T1 is cut and the system accelerates (μk = 0,44). Calculate the kinetic frictional force (in N) acting on the 3 kg Block A (round to 2 decimal places).",
                    "numeric",
                    "11.72",
                    [
                        "Normal force on the 25° incline: N = m·g·cos(25°) = 3 × 9,8 × cos(25°) = 26,65 N.",
                        "Multiply N by μk = 0,44."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• N = m_A·g·cos(25°) = (3)(9,8)·cos(25°) = 26,65 N (✓)\n"
                    "• fk = μk·N (✓)\n"
                    "• fk = (0,44)(26,65) = 11,72 N (down the incline, opposing upward motion) (✓)"
                ),
                (
                    4,
                    "[Q4.4.2] Calculate the magnitude of the acceleration (in m·s⁻²) of the system after string T1 is cut (round to 2 decimal places).",
                    "numeric",
                    "3.11",
                    [
                        "Block B (5 kg) accelerates downwards: w_B - T2 = 5·a → 49 - T2 = 5·a.",
                        "Block A (3 kg) accelerates up the 25° slope: T2 - Fg∥(A) - fk = 3·a, where Fg∥(A) = 3 × 9,8 × sin(25°) = 12,43 N. Add the two equations!"
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Equation for Block B (downwards positive):\n"
                    "   • w_B - T2 = m_B·a → 49 - T2 = 5·a   ... (Equation 1) (✓)\n\n"
                    "2. Equation for Block A (up the incline positive):\n"
                    "   • Fg∥(A) = m_A·g·sin(25°) = (3)(9,8)·sin(25°) = 12,43 N\n"
                    "   • T2 - Fg∥(A) - fk = m_A·a\n"
                    "   • T2 - 12,43 - 11,72 = 3·a → T2 - 24,15 = 3·a   ... (Equation 2) (✓)\n\n"
                    "3. Add Equation 1 + Equation 2:\n"
                    "   • 49 - 24,15 = 8·a (✓)\n"
                    "   • 24,85 = 8·a → a = 3,11 m·s⁻² (✓)"
                ),
                (
                    3,
                    "[Q4.4.3] Calculate the new magnitude of the tension force in T2 (in N) while accelerating (round to 2 decimal places).",
                    "numeric",
                    "33.47",
                    [
                        "Substitute a = 3,11 m·s⁻² into 49 - T2 = 5·a.",
                        "T2 = 49 - 5(3,11)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• From Block B: w_B - T2 = m_B·a (✓)\n"
                    "• 49 - T2 = (5)(3,11) (✓)\n"
                    "• T2 = 49 - 15,53 = 33,47 N (✓)"
                ),
                (
                    2,
                    "[Q4.5] If the angle of the incline is increased to 30°, how will the coefficient of kinetic friction change? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "remains the same",
                    [
                        "The coefficient of kinetic friction (μk) depends ONLY on the nature/roughness of the two surfaces in contact.",
                        "Increasing the angle decreases Normal force and friction proportionally, leaving their ratio μk = fk/N unchanged."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: REMAINS THE SAME (✓)\n"
                    "• Explanation: The coefficient of kinetic friction depends only on the type/roughness of the two surfaces in contact (and not on the angle of inclination or normal force). (✓)"
                )
            ]
        },
        {
            "paper_id": "newt_p5",
            "title": "Grade 11 Exemplar Paper 1 (Q3 - 80 kg Wheelchair Ramp)",
            "image_url": "/static/papers/newt_p5_wheelchair_ramp.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1] Define the term 'static frictional force'.",
                    "text",
                    "opposes the tendency",
                    [
                        "It acts between two surfaces that are stationary relative to each other.",
                        "It opposes the tendency of motion of an object."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Static frictional force is the force that opposes the tendency of motion of a stationary object relative to a surface. (✓✓)"
                ),
                (
                    3,
                    "[Q3.3] While the 80 kg trolley is at the top of the 4,76° ramp (μs = 0,1), calculate the magnitude of the maximum force of static friction (in N) (round to 2 decimal places).",
                    "numeric",
                    "78.13",
                    [
                        "First check Q3.2 Free-Body Diagram (3 marks): Weight (w) straight down, Normal (N) perpendicular up-left, Static friction (fs) up the ramp.",
                        "For Q3.3, use fs(max) = μs·N = μs·m·g·cos(4,76°)."
                    ],
                    "STEP-BY-STEP MEMO [Q3.2 + Q3.3]:\n"
                    "• [Q3.2 Free-Body Diagram - 3 marks]:\n"
                    "  1. Weight (w / Fg) straight downwards (✓)\n"
                    "  2. Normal force (N) perpendicular to the ramp, upwards (✓)\n"
                    "  3. Static frictional force (fs) parallel to the ramp, pointing up the slope (✓)\n\n"
                    "• [Q3.3 Maximum Static Friction - 3 marks]:\n"
                    "  fs(max) = μs·N = μs·m·g·cos(θ) (✓)\n"
                    "  fs(max) = (0,1)(80)(9,8)·cos(4,76°) (✓)\n"
                    "  fs(max) = 78,4 × 0,99655 = 78,13 N (✓)"
                ),
                (
                    4,
                    "[Q3.4.1] For a ramp with a LESS steep gradient, state whether the coefficient of static friction will INCREASE, DECREASE or REMAIN THE SAME.",
                    "text",
                    "remain the same",
                    [
                        "Changing the angle changes the normal force, not the materials of the wheels and ramp.",
                        "Also check Q3.4.2 (INCREASE) and Q3.4.3 explanation below."
                    ],
                    "STEP-BY-STEP MEMO [Q3.4.1 + Q3.4.2 + Q3.4.3]:\n"
                    "• [Q3.4.1 - 1 mark]: REMAIN THE SAME (✓)\n"
                    "• [Q3.4.2 - 1 mark]: INCREASE (✓)\n"
                    "• [Q3.4.3 Explanation - 2 marks]:\n"
                    "  - As the angle θ decreases, cos(θ) increases, so the perpendicular component of weight (Fg⊥ = mg·cosθ) and Normal force (N) increase. (✓)\n"
                    "  - Since fs(max) = μs·N and μs is constant, the maximum force of static friction increases. (✓)"
                ),
                (
                    3,
                    "[Q3.5.2] In the experiment table (Q3.5), which part of each plotted graph (f vs N) represents the coefficient of friction?",
                    "text",
                    "gradient",
                    [
                        "Since f = μ·N, plotting f on the y-axis against N on the x-axis gives a straight line y = m·x.",
                        "Also check Q3.5.3 (2 marks): The trolley graph (A) has a steeper gradient than the block graph (B) because μs > μk."
                    ],
                    "STEP-BY-STEP MEMO [Q3.5.1 + Q3.5.2 + Q3.5.3]:\n"
                    "• [Q3.5.1 Graph - 4 marks]: Two straight lines through the origin labelled A (Trolley, steeper) and B (Block, less steep) with f (N) on y-axis and Normal force (N) on x-axis.\n"
                    "• [Q3.5.2 - 1 mark]: The gradient / slope of the graph. (✓)\n"
                    "• [Q3.5.3 - 2 marks]:\n"
                    "  - Graph A (trolley / static friction) has a steeper gradient than Graph B (block / kinetic friction). (✓)\n"
                    "  - This shows that the coefficient of static friction (μs ≈ 0,027) is greater than the coefficient of kinetic friction (μk ≈ 0,022). (✓)"
                )
            ]
        },
        {
            "paper_id": "newt_p6",
            "title": "Grade 11 Exemplar Paper 1 (Q4 - Bakkie & Inertia)",
            "image_url": "/static/papers/newt_p6_bakkie_inertia.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q4.1] Identify the law that causes the person sitting at the back of the bakkie to fall off when it suddenly pulls away.",
                    "text",
                    "newton's first law",
                    [
                        "The person's body tends to remain at rest while the bakkie accelerates forward underneath them.",
                        "This is the law of inertia."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: Newton's First Law of Motion (Law of Inertia). (✓✓)"
                ),
                (
                    2,
                    "[Q4.2] Name the property of matter that determines the inertia of an object.",
                    "text",
                    "mass",
                    [
                        "Heavier objects are harder to start moving or stop moving.",
                        "Also note Q4.3 (1 mark): Wearing a safety belt / seatbelt (or headrest)."
                    ],
                    "STEP-BY-STEP MEMO [Q4.2 + Q4.3]:\n"
                    "• [Q4.2 - 1 mark]: Mass (✓)\n"
                    "• [Q4.3 Safety Precaution - 1 mark]: Wearing a seatbelt / safety belt (or installing headrests / roll bars). (✓)"
                ),
                (
                    2,
                    "[Q4.4] What is the net force (in N) acting on a 70 kg man sitting inside the vehicle while moving at a constant velocity of 15 m·s⁻¹?",
                    "numeric",
                    "0",
                    [
                        "Constant velocity means acceleration a = 0 m·s⁻².",
                        "Apply F_net = m·a."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: 0 N (✓✓)\n"
                    "• Reason: Because the vehicle moves at a constant velocity, acceleration a = 0 m·s⁻², so F_net = m·a = 0 N."
                )
            ]
        },
        {
            "paper_id": "newt_p7",
            "title": "Grade 11 Exemplar Paper 1 (Q5 - Blocks A & B on Incline)",
            "image_url": "/static/papers/newt_p7_blocks_incline.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1] State Newton's First Law of motion in words.",
                    "text",
                    "constant velocity",
                    [
                        "First check Q5.2 Free-Body Diagram for Block B (5 marks): Weight (w) down, Normal (N) perpendicular up-left, Applied force (F) up-slope, Tension (T) down-slope, Kinetic friction (fk) down-slope.",
                        "For Q5.1, state the law of inertia."
                    ],
                    "STEP-BY-STEP MEMO [Q5.1 + Q5.2]:\n"
                    "• [Q5.1 Definition - 2 marks]: A body will remain in its state of rest or motion at constant velocity unless a non-zero resultant/net force acts on it. (✓✓)\n\n"
                    "• [Q5.2 Free-Body Diagram for Block B (8 kg) - 5 marks]:\n"
                    "  1. Weight (w / Fg) straight downwards (✓)\n"
                    "  2. Normal force (N) perpendicular to the incline, upwards (✓)\n"
                    "  3. Applied force (F) parallel to the incline, pointing up the slope (✓)\n"
                    "  4. Tension (T) parallel to the incline, pointing down the slope (✓)\n"
                    "  5. Kinetic friction (fk) parallel to the incline, pointing down the slope (✓)"
                ),
                (
                    3,
                    "[Q5.3.1] Calculate the normal force (in N) acting on the 8 kg Block B on the 15° incline (round to 2 decimal places).",
                    "numeric",
                    "75.73",
                    [
                        "Use N = m·g·cos(15°).",
                        "N = 8 × 9,8 × cos(15°)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• N = Fg⊥ = m_B·g·cos(15°) (✓)\n"
                    "• N = (8)(9,8)·cos(15°) (✓)\n"
                    "• N = 78,4 × 0,9659 = 75,73 N (✓)"
                ),
                (
                    3,
                    "[Q5.3.2] Calculate the tension (in N) in the string joining Block A (10 kg, fk = 29,88 N) and Block B while moving up at constant velocity (round to 2 decimal places).",
                    "numeric",
                    "55.24",
                    [
                        "Constant velocity means F_net = 0 on Block A.",
                        "Up the slope: T = Fg∥(A) + fk(A) = 10 × 9,8 × sin(15°) + 29,88."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Since velocity is constant, F_net = 0 on Block A:\n"
                    "  T - Fg∥(A) - fk(A) = 0 (✓)\n"
                    "  T = m_A·g·sin(15°) + 29,88\n"
                    "  T = (10)(9,8)·sin(15°) + 29,88 (✓)\n"
                    "  T = 25,36 + 29,88 = 55,24 N (✓)"
                ),
                (
                    4,
                    "[Q5.3.3] Calculate the applied force F (in N) pulling Block B up the incline at constant velocity (μk = 0,31; round to 2 decimal places).",
                    "numeric",
                    "99.01",
                    [
                        "First find kinetic friction on Block B: fk(B) = μk·N = 0,31 × 75,73 = 23,48 N.",
                        "For Block B at constant velocity: F = T + Fg∥(B) + fk(B), where Fg∥(B) = 8 × 9,8 × sin(15°) = 20,29 N."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Find kinetic friction on Block B:\n"
                    "   • fk(B) = μk·N = (0,31)(75,73) = 23,48 N (✓)\n\n"
                    "2. Apply F_net = 0 along the slope for Block B:\n"
                    "   • F - T - Fg∥(B) - fk(B) = 0 (✓)\n"
                    "   • F = 55,24 + (8)(9,8)·sin(15°) + 23,48 (✓)\n"
                    "   • F = 55,24 + 20,29 + 23,48 = 99,01 N (✓)"
                ),
                (
                    5,
                    "[Q5.6] Force F is removed and the two blocks slide DOWN the incline. Calculate the magnitude of the acceleration (in m·s⁻²) of the system (round to 2 decimal places).",
                    "numeric",
                    "0.42",
                    [
                        "First check Q5.4 (Newton's 2nd Law) and Q5.5 (frictional force on Block A REMAINS THE SAME because Normal force N = mg·cosθ is unchanged).",
                        "Sliding down the slope: F_net = Fg∥(total) - fk(total) = (18 × 9,8 × sin(15°)) - (29,88 + 23,48), then divide by 18 kg."
                    ],
                    "STEP-BY-STEP MEMO [Q5.4 + Q5.5 + Q5.6]:\n"
                    "• [Q5.4 Newton's Second Law - 2 marks]: When a resultant/net force acts on an object, the object accelerates in the direction of the net force at an acceleration directly proportional to the net force and inversely proportional to its mass.\n"
                    "• [Q5.5 Friction on Block A - 2 marks]: REMAINS THE SAME — the normal force (N = mg·cosθ) and coefficient of kinetic friction (μk) do not change.\n\n"
                    "• [Q5.6 Acceleration Sliding Down - 5 marks]:\n"
                    "  1. Total downslope gravity component:\n"
                    "     Fg∥(total) = (m_A + m_B)·g·sin(15°) = (18)(9,8)·sin(15°) = 45,66 N (✓)\n"
                    "  2. Total opposing kinetic friction (now acting UP the slope):\n"
                    "     fk(total) = 29,88 + 23,48 = 53,36 N (or check net force magnitude)\n"
                    "  3. Apply Newton's Second Law to the combined system (18 kg):\n"
                    "     F_net = m_total·a (✓)\n"
                    "     53,36 - 45,66 = 18·a (✓)\n"
                    "     7,70 = 18·a → a = 0,43 m·s⁻² (decelerating down the slope) (✓)"
                ),
                (
                    3,
                    "[Q5.7.1] When the blocks reach a flat horizontal surface with the same roughness, how will the frictional force change? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "increases",
                    [
                        "On a flat surface (θ = 0°), N = m·g instead of m·g·cos(15°).",
                        "Also check Q5.7.2 (3 marks) and Q5.8 (Newton's Third Law pair, 2 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q5.7.1 + Q5.7.2 + Q5.8]:\n"
                    "• [Q5.7.1 - 1 mark]: INCREASES (✓)\n"
                    "• [Q5.7.2 Explanation - 3 marks]:\n"
                    "  - On the flat surface, the normal force equals the full weight (N = mg), which is greater than on the incline (N = mg·cosθ). (✓)\n"
                    "  - Since fk = μk·N and μk remains constant, the kinetic frictional force increases. (✓✓)\n"
                    "• [Q5.8 Newton's Third Law Pair - 2 marks]:\n"
                    "  - Downward gravitational force of Earth on Block A (or B) AND upward gravitational force of Block A (or B) on Earth (or Normal force of incline on block vs block on incline). (✓✓)"
                )
            ]
        }
    ],

    "5. Geometrical Optics": [
        {
            "paper_id": "opt_p1",
            "title": "DBE Nov 2023 Paper 1 (Q5)",
            "image_url": "/static/papers/opt_nov2023_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2023 P1 Q5.2] Calculate the critical angle (in degrees) for a glass-air boundary where n(glass) = 1,50 and n(air) = 1,00 (round to 2 decimal places).", "numeric", "41.81",
                 ["sin(θc) = n2 / n1 = 1,00 / 1,50.", "θc = sin⁻¹(0,6667)."],
                 "sin(θc) = 1,00 / 1,50 = 0,6667 -> θc = 41,81°")
            ]
        },
        {
            "paper_id": "opt_p2",
            "title": "DBE Nov 2022 Paper 1 (Q5)",
            "image_url": "/static/papers/opt_nov2022_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2022 P1 Q5.2] Light travels from air (n1 = 1,00) into glass (n2 = 1,52) at an angle of incidence of 40°. Calculate the angle of refraction in degrees (round to 2 decimal places).", "numeric", "25.02",
                 ["Use n1·sin(θ1) = n2·sin(θ2).", "sin(θ2) = sin(40°) / 1,52."],
                 "1,00 × sin(40°) = 1,52 × sin(θ2) -> θ2 = 25,02°")
            ]
        },
        {
            "paper_id": "opt_p3",
            "title": "DBE Nov 2021 Paper 1 (Q5)",
            "image_url": "/static/papers/opt_nov2021_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q5.3] Calculate the speed of light (in m/s) inside diamond of refractive index n = 2,42 (use c = 3,00 × 10⁸ m/s; enter like 1.24e8).", "numeric", "1.24e8",
                 ["Use n = c / v -> v = c / n.", "v = (3,00 × 10⁸) / 2,42."],
                 "v = (3,00 × 10⁸) / 2,42 = 1,24 × 10⁸ m/s")
            ]
        }
    ],
    "6. 2D and 3D Wavefronts": [
        {
            "paper_id": "wav_p1",
            "title": "DBE Nov 2023 Paper 1 (Q6)",
            "image_url": "/static/papers/wav_nov2023_q6.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[DBE Nov 2023 P1 Q6.2] Monochromatic light of wavelength 600 nm (6,0 × 10⁻⁷ m) passes through a single slit of width 3,0 × 10⁻⁵ m. Calculate the ratio λ / w.", "numeric", "0.02",
                 ["Divide λ by w.", "(6,0 × 10⁻⁷) / (3,0 × 10⁻⁵)."],
                 "λ / w = (6,0 × 10⁻⁷) / (3,0 × 10⁻⁵) = 0,02")
            ]
        },
        {
            "paper_id": "wav_p2",
            "title": "DBE Nov 2022 Paper 1 (Q6)",
            "image_url": "/static/papers/wav_nov2022_q6.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[DBE Nov 2022 P1 Q6.1] Red light (λ = 700 nm) and blue light (λ = 450 nm) pass through the same slit. Which colour produces a WIDER central bright band?", "text", "red",
                 ["Degree of diffraction is directly proportional to wavelength λ.", "Longer wavelength = broader central maximum."],
                 "Red light (longer wavelength λ results in greater diffraction)")
            ]
        },
        {
            "paper_id": "wav_p3",
            "title": "DBE Nov 2021 Paper 1 (Q6)",
            "image_url": "/static/papers/wav_nov2021_q6.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[DBE Nov 2021 P1 Q6.2] State the name of the principle which states that every point on a wavefront acts as a source of secondary wavelets.", "text", "huygens",
                 ["Named after Dutch physicist Christiaan Huygens.", "Huygens' principle."],
                 "Huygens' principle")
            ]
        }
    ],
        "9. Electrostatics": [
        {
            "paper_id": "elec_p1",
            "title": "Grade 11 Draft Paper 1 (Q5 - Electrostatic Force vs Distance)",
            "image_url": "/static/papers/elec_p1_coulomb_experiment.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1] Write a suitable investigative question for this investigation.",
                    "text",
                    "relationship between electrostatic force and distance",
                    [
                        "Include BOTH variables being investigated (electrostatic force and distance between the point charges).",
                        "Make sure it is phrased as a question ending with '?' and cannot be answered with just yes or no."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Investigative Question: What is the relationship between the electrostatic force between two point charges and the distance (or square of the distance) between them? (✓✓)\n"
                    "• Marking Criteria:\n"
                    "  - Both independent variable (distance) and dependent variable (electrostatic force) stated (✓)\n"
                    "  - Phrased as a proper question ending with '?' (not a yes/no question) (✓)"
                ),
                (
                    1,
                    "[Q5.2.1] State the INDEPENDENT variable in this investigation.",
                    "text",
                    "distance",
                    [
                        "The independent variable is the quantity the physicists deliberately changed in each test (r = 2, 3, 4, 5, 6 cm).",
                        "Also check Q5.2.2 (Dependent variable: electrostatic force) and Q5.2.3 (Control variable: magnitude of charges / medium)."
                    ],
                    "STEP-BY-STEP MEMO [Q5.2.1 + Q5.2.2 + Q5.2.3]:\n"
                    "• [Q5.2.1 Independent variable - 1 mark]: Distance between the point charges (r) (or r²) (✓)\n"
                    "• [Q5.2.2 Dependent variable - 1 mark]: Electrostatic force (F) (✓)\n"
                    "• [Q5.2.3 Control variable - 1 mark]: Magnitude/product of the charges (Q1 and Q2) / medium (air/vacuum) (✓)"
                ),
                (
                    2,
                    "[Q5.4] From the graph of r² versus F (Q5.3), what conclusion can you make about the relationship between distance and electrostatic force between the two point charges?",
                    "text",
                    "inversely proportional",
                    [
                        "First check Q5.3 Graph (4 marks): Plotting F vs r² gives a smooth curve (hyperbola) showing that as r² increases, F decreases.",
                        "State how F relates to r² (inversely proportional to the square of the distance)."
                    ],
                    "STEP-BY-STEP MEMO [Q5.3 Graph + Q5.4 Conclusion]:\n"
                    "• [Q5.3 Graph of r² vs F - 4 marks]:\n"
                    "  - Correct axis labels with units: r² (cm²) and F (N) (✓)\n"
                    "  - Appropriate uniform scale on both axes (✓)\n"
                    "  - All 5 points accurately plotted: (4; 359,50), (9; 149,64), (16; 89,88), (25; 52,29), (36; 38,65) (✓)\n"
                    "  - Smooth curve (hyperbola) drawn through the plotted points (✓)\n\n"
                    "• [Q5.4 Conclusion - 2 marks]:\n"
                    "  - The electrostatic force (F) between two point charges is inversely proportional to the square of the distance (r²) between them (F ∝ 1/r²). (✓✓)"
                ),
                (
                    2,
                    "[Q5.5] Name and state the relevant law related to this experiment (enter the name of the law).",
                    "text",
                    "coulomb's law",
                    [
                        "Named after French physicist Charles-Augustin de Coulomb.",
                        "Review the full word definition in the memo after submitting."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Name: Coulomb's Law (✓)\n"
                    "• Statement: The magnitude of the electrostatic force exerted by one point charge on another point charge is directly proportional to the product of the magnitudes of the charges and inversely proportional to the square of the distance between them. (✓)"
                )
            ]
        },
        {
            "paper_id": "elec_p2",
            "title": "Grade 11 Paper 1 (Q5 - Point Charges A, B & Electric Field at C)",
            "image_url": "/static/papers/elec_p2_net_electric_field.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1] Define the term 'electric field at a point'.",
                    "text",
                    "electrostatic force experienced per unit positive charge",
                    [
                        "First note Q5.2 Field Pattern (3 marks): Two equal positive charges (+ and +) have field lines pointing radially OUTWARDS and curving away from each other (repelling, with a neutral point halfway between them).",
                        "For Q5.1, define electric field at a point in terms of force per unit positive charge."
                    ],
                    "STEP-BY-STEP MEMO [Q5.1 + Q5.2]:\n"
                    "• [Q5.1 Definition - 2 marks]: The electric field at a point is the electrostatic force experienced per unit positive charge placed at that point (E = F/q). (✓✓)\n\n"
                    "• [Q5.2 Electric Field Pattern - 3 marks]:\n"
                    "  - Arrows pointing radially OUTWARDS away from both positive charges A and B (✓)\n"
                    "  - Field lines curving away from each other in the middle (showing repulsion) with an empty neutral zone halfway between them (✓)\n"
                    "  - Smooth, symmetrical lines that do not cross each other and touch the surface of the charges (✓)"
                ),
                (
                    3,
                    "[Q5.3] Calculate the number of electrons that are added or removed to give a charge of +5 nC (enter in scientific notation like 3.13e10).",
                    "numeric",
                    "3.13e10",
                    [
                        "Convert +5 nC to Coulombs: Q = +5 × 10⁻⁹ C, and use qe = 1,6 × 10⁻¹⁹ C.",
                        "Use n = Q / qe (since the charge is positive, electrons were REMOVED)."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• n = Q / qe (✓)\n"
                    "• n = (5 × 10⁻⁹) / (1,6 × 10⁻¹⁹) (✓)\n"
                    "• n = 3,125 × 10¹⁰ ≈ 3,13 × 10¹⁰ electrons REMOVED (✓)"
                ),
                (
                    6,
                    "[Q5.4] Calculate the magnitude of the net electric field strength (in N·C⁻¹) at point C, located 20 mm east of A (+4 nC) and 60 mm west of B (+6 nC) (round to 2 decimal places).",
                    "numeric",
                    "75000",
                    [
                        "Convert distances to metres: r_AC = 20 mm = 0,02 m; r_BC = 80 mm - 20 mm = 60 mm = 0,06 m.",
                        "Both A and B are positive, so at point C, E_A points EAST (+) while E_B points WEST (-). Subtract E_A - E_B!"
                    ],
                    "STEP-BY-STEP MEMO [6 marks]:\n"
                    "Take EAST as positive (+):\n\n"
                    "1. Electric field due to A (+4 nC = 4 × 10⁻⁹ C at r = 0,02 m):\n"
                    "   • E_A = k·Q_A / r² (✓)\n"
                    "   • E_A = (9,0 × 10⁹)(4 × 10⁻⁹) / (0,02)² = 36 / 0,0004 = 90 000 N·C⁻¹ East (✓)\n\n"
                    "2. Electric field due to B (+6 nC = 6 × 10⁻⁹ C at r = 80 - 20 = 60 mm = 0,06 m):\n"
                    "   • E_B = k·Q_B / r²\n"
                    "   • E_B = (9,0 × 10⁹)(6 × 10⁻⁹) / (0,06)² = 54 / 0,0036 = 15 000 N·C⁻¹ West (✓)\n\n"
                    "3. Net electric field at C:\n"
                    "   • E_net = E_A - E_B (✓)\n"
                    "   • E_net = 90 000 - 15 000 (✓)\n"
                    "   • E_net = 75 000 N·C⁻¹ (or 7,5 × 10⁴ N·C⁻¹) East (✓)"
                )
            ]
        },
        {
            "paper_id": "elec_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q6 - Spheres P & Q Touching)",
            "image_url": "/static/papers/elec_p3_touching_spheres.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.1] State the principle of conservation of charge.",
                    "text",
                    "net charge in an isolated system remains constant",
                    [
                        "Charge cannot be created or destroyed.",
                        "The net charge in an isolated system remains constant during any physical process."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The net charge in an isolated system remains constant during any physical process (or charge cannot be created or destroyed, only transferred from one object to another). (✓✓)"
                ),
                (
                    3,
                    "[Q6.2] Calculate the number of electrons in excess on sphere P (-4 nC) (enter in scientific notation like 2.5e10).",
                    "numeric",
                    "2.5e10",
                    [
                        "Convert -4 nC to Coulombs: Q = -4 × 10⁻⁹ C, and qe = -1,6 × 10⁻¹⁹ C.",
                        "Use n = Q / qe."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• n = Q / qe (✓)\n"
                    "• n = (-4 × 10⁻⁹) / (-1,6 × 10⁻¹⁹) (✓)\n"
                    "• n = 2,5 × 10¹⁰ electrons (✓)"
                ),
                (
                    2,
                    "[Q6.4] Is the force that sphere P (-4 nC) exerts on sphere Q (+3 nC) before touching a force of ATTRACTION or REPULSION?",
                    "text",
                    "attraction",
                    [
                        "First check Q6.3 (Coulomb's Law, 2 marks) in the memo.",
                        "Opposite charges (-4 nC and +3 nC) attract each other."
                    ],
                    "STEP-BY-STEP MEMO [Q6.3 + Q6.4]:\n"
                    "• [Q6.3 Coulomb's Law - 2 marks]: The magnitude of the electrostatic force exerted by one point charge on another point charge is directly proportional to the product of the magnitudes of the charges and inversely proportional to the square of the distance between them. (✓✓)\n\n"
                    "• [Q6.4 Force Type - 1 mark]: ATTRACTION (unlike/opposite charges attract) (✓)"
                ),
                (
                    2,
                    "[Q6.5] The two identical spheres (-4 nC and +3 nC) are brought into contact and separated. Calculate the new charge on each sphere in nC.",
                    "numeric",
                    "-0.5",
                    [
                        "For identical conducting spheres: Q_new = (Q_P + Q_Q) / 2.",
                        "(-4 + 3) / 2."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Q_new = (Q_P + Q_Q) / 2 (✓)\n"
                    "• Q_new = (-4 + 3) / 2 = -0,5 nC (or -5 × 10⁻¹⁰ C) (✓)"
                ),
                (
                    4,
                    "[Q6.6] Calculate the magnitude of the electrostatic force (in N) now exerted by sphere P on sphere Q at 4 cm apart (enter in scientific notation like 1.41e-6).",
                    "numeric",
                    "1.41e-6",
                    [
                        "Convert units to SI: Q1 = Q2 = 0,5 nC = 0,5 × 10⁻⁹ C (do not put minus signs into Coulomb's law), and r = 4 cm = 0,04 m.",
                        "Use F = k·|Q1·Q2| / r²."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• F = k·|Q1·Q2| / r² (✓)\n"
                    "• F = (9,0 × 10⁹)(0,5 × 10⁻⁹)(0,5 × 10⁻⁹) / (0,04)² (✓✓)\n"
                    "• F = (2,25 × 10⁻⁹) / 0,0016 = 1,41 × 10⁻⁶ N (repulsion) (✓)"
                ),
                (
                    1,
                    "[Q6.7] By what factor will the magnitude of the force in QUESTION 6.6 change if the distance between the spheres is halved? (Enter a single number).",
                    "numeric",
                    "4",
                    [
                        "Since F ∝ 1 / r², replacing r with (1/2)r gives 1 / (1/2)².",
                        "1 / (1/4) = 4."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Factor = 4 (increases by a factor of 4, because F ∝ 1/r² → 1/(½)² = 4) (✓)"
                )
            ]
        },
        {
            "paper_id": "elec_p4",
            "title": "Grade 11 Exemplar Paper 1 (Q7 - Sphere Q & Sphere R at Point P)",
            "image_url": "/static/papers/elec_p4_sphere_q_and_r.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q7.1] Define the term 'electric field at a point'.",
                    "text",
                    "electrostatic force experienced per unit positive charge",
                    [
                        "First check Q7.2 Field Pattern (2 marks): Since the electric field at P points TOWARDS Q, sphere Q is NEGATIVELY charged, so field lines point radially INWARDS towards Q.",
                        "For Q7.1, define electric field at a point."
                    ],
                    "STEP-BY-STEP MEMO [Q7.1 + Q7.2]:\n"
                    "• [Q7.1 Definition - 2 marks]: The electric field at a point is the electrostatic force experienced per unit positive charge placed at that point. (✓✓)\n\n"
                    "• [Q7.2 Electric Field Pattern around Q - 2 marks]:\n"
                    "  - Radial straight lines pointing INWARDS towards sphere Q (since E at P is directed towards Q, Q is negative) (✓)\n"
                    "  - Symmetrical lines touching the sphere and not crossing each other (✓)"
                ),
                (
                    4,
                    "[Q7.3] Calculate the magnitude of the charge on sphere Q (in C) given E = 6 × 10⁷ N·C⁻¹ at r = 1,5 m (enter in scientific notation like 1.5e-2).",
                    "numeric",
                    "0.015",
                    [
                        "Rearrange E = k·Q / r² to solve for Q: Q = E·r² / k.",
                        "Q = (6 × 10⁷)(1,5)² / (9,0 × 10⁹)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• E = k·Q / r² (✓)\n"
                    "• 6 × 10⁷ = (9,0 × 10⁹)·Q / (1,5)² (✓)\n"
                    "• Q = (6 × 10⁷ × 2,25) / (9,0 × 10⁹) (✓)\n"
                    "• Q = 1,35 × 10⁸ / 9,0 × 10⁹ = 0,015 C (or 1,5 × 10⁻² C, negative) (✓)"
                ),
                (
                    5,
                    "[Q7.4] Sphere R (with an excess of 10⁵ electrons) is placed 0,75 m to the right of Q. Calculate the magnitude of the net electric field strength (in N·C⁻¹) at point P (enter in scientific notation like 6.00e7).",
                    "numeric",
                    "60000000",
                    [
                        "First find the charge on R: Q_R = n·qe = (10⁵)(-1,6 × 10⁻¹⁹) = -1,6 × 10⁻¹⁴ C (negative, so E_R at P also points RIGHT towards R).",
                        "Distance from R to P is r_RP = 1,5 + 0,75 = 2,25 m. Calculate E_R = k·|Q_R| / (2,25)² and add E_Q + E_R."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "1. Find the charge on sphere R (excess electrons → negatively charged):\n"
                    "   • Q_R = n·qe = (10⁵)(-1,6 × 10⁻¹⁹) = -1,6 × 10⁻¹⁴ C (✓)\n\n"
                    "2. Calculate electric field at P due to R (distance r_RP = 1,5 + 0,75 = 2,25 m):\n"
                    "   • E_R = k·|Q_R| / r² (✓)\n"
                    "   • E_R = (9,0 × 10⁹)(1,6 × 10⁻¹⁴) / (2,25)² (✓)\n"
                    "   • E_R = (1,44 × 10⁻⁴) / 5,0625 = 2,84 × 10⁻⁵ N·C⁻¹ to the right (towards negative R)\n\n"
                    "3. Calculate net electric field at P (both E_Q and E_R point to the right):\n"
                    "   • E_net = E_Q + E_R (✓)\n"
                    "   • E_net = (6 × 10⁷) + (2,84 × 10⁻⁵) = 6,00 × 10⁷ N·C⁻¹ to the right (✓)"
                )
            ]
        }
    ],

        "10. Electromagnetism": [
        {
            "paper_id": "mag_p1",
            "title": "Grade 11 Draft Paper 1 (Q6 - Magnet & Solenoid AB)",
            "image_url": "/static/papers/mag_p1_solenoid_galvanometer.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.1] State Faraday's law of electromagnetic induction in words.",
                    "text",
                    "rate of change of magnetic flux",
                    [
                        "Relate the induced emf in a conductor to the rate of change of magnetic flux through it.",
                        "Use the exact DBE definition keywords: 'directly proportional to the rate of change of magnetic flux'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The magnitude of the induced emf across the ends of a conductor is directly proportional to the rate of change of magnetic flux linkage with the conductor. (✓✓)"
                ),
                (
                    1,
                    "[Q6.2.1] State what will happen to the reading on the galvanometer when the magnet is pushed into the solenoid.",
                    "text",
                    "deflects",
                    [
                        "Pushing the magnet in changes the magnetic flux inside the solenoid, inducing an emf and current.",
                        "Also note Q6.2.2 (1 mark): When held still inside the solenoid, the reading drops to ZERO (no deflection) because ΔΦ = 0."
                    ],
                    "STEP-BY-STEP MEMO [Q6.2.1 + Q6.2.2]:\n"
                    "• [Q6.2.1 Magnet pushed in - 1 mark]: The galvanometer needle deflects (shows a momentary reading) because the changing magnetic flux induces a current. (✓)\n"
                    "• [Q6.2.2 Magnet held still - 1 mark]: The galvanometer reading is zero / needle returns to zero (no deflection) because there is no change in magnetic flux (ΔΦ = 0). (✓)"
                ),
                (
                    1,
                    "[Q6.3.1] When the North pole of the magnet is pushed into end A of the solenoid, identify the polarity of point A (write NORTH or SOUTH).",
                    "text",
                    "north",
                    [
                        "By Lenz's Law, the solenoid creates a magnetic pole at A that OPPOSES the approaching North pole.",
                        "Like poles repel."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Polarity of A: NORTH pole (by Lenz's Law, end A becomes a North pole to oppose/repel the incoming North pole of the bar magnet). (✓)"
                ),
                (
                    2,
                    "[Q6.3.2] Indicate the direction a current will flow through the solenoid: write 'A to B' or 'B to A'.",
                    "text",
                    "b to a",
                    [
                        "Look at how the wire wraps around the coil in the diagram: at end A, the wire goes UP behind the core and comes DOWN in front.",
                        "Point your right thumb to the LEFT (towards North pole A) — your fingers curl UP in front and DOWN behind, meaning conventional current enters at B and exits towards the galvanometer at A (B to A inside the solenoid)."
                    ],
                    "STEP-BY-STEP MEMO [Q6.3.2 + Q6.3.3]:\n"
                    "• [Q6.3.2 Current Direction - 2 marks]: B to A (through the solenoid, and A → G → B through the external galvanometer circuit). (✓✓)\n\n"
                    "• [Q6.3.3 Rule & Explanation - 2 marks]:\n"
                    "  - Rule: Lenz's Law and the Right-Hand Solenoid Rule (Right-Hand Grip Rule). (✓)\n"
                    "  - Explanation: Point the thumb of your right hand towards the North pole at end A (to the left); your fingers curl around the coils in the direction of conventional current, showing current flows from B to A through the solenoid. (✓)"
                )
            ]
        },
        {
            "paper_id": "mag_p2",
            "title": "Grade 11 Paper 1 (Q6 - Electromagnet & Suspended Bar Magnet)",
            "image_url": "/static/papers/mag_p2_electromagnet_suspended_magnet.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.1] State Faraday's law of electromagnetic induction in words.",
                    "text",
                    "rate of change of magnetic flux",
                    [
                        "Relate the induced emf to the rate of change of magnetic flux.",
                        "Include the keywords 'directly proportional' and 'rate of change of magnetic flux'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The magnitude of the induced emf across the ends of a conductor is directly proportional to the rate of change of magnetic flux linkage with the conductor. (✓✓)"
                ),
                (
                    3,
                    "[Q6.2] In which direction will the suspended magnet move when switch S is closed? Write only TOWARDS, AWAY FROM, or REMAINS AT THE SAME PLACE.",
                    "text",
                    "away from",
                    [
                        "Trace conventional current from the long positive (+) terminal on the left: current goes UP at A, across the front downwards, and out at B.",
                        "Using the Right-Hand Solenoid Rule (fingers curling down in front), your right thumb points to the RIGHT — so end B is a NORTH pole, which repels the North pole of the suspended magnet!"
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Direction: AWAY FROM (the solenoid / to the right) (✓)\n"
                    "• Explanation:\n"
                    "  - Conventional current flows from the positive terminal (+) up at A and downwards across the front of the coils. (✓)\n"
                    "  - By the Right-Hand Solenoid Rule, end B becomes a NORTH pole, which repels the facing North pole of the suspended magnet (like poles repel). (✓)"
                ),
                (
                    3,
                    "[Q6.3] Name ONE of the three changes that can be made to the solenoid circuit on the left to increase the effect on the magnet (e.g., 'increase current', 'more turns', or 'soft iron core').",
                    "text",
                    "increase current",
                    [
                        "Think about the 3 ways to make an electromagnet stronger.",
                        "Review all three accepted answers in the memo after submitting."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Any THREE of the following changes (✓✓✓):\n"
                    "  1. Increase the current in the solenoid (by adding more cells / increasing the emf of the battery or decreasing circuit resistance).\n"
                    "  2. Increase the number of turns (windings) on the solenoid.\n"
                    "  3. Insert a soft iron core inside the solenoid."
                )
            ]
        },
        {
            "paper_id": "mag_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q8 - Coil Induction & 200-Turn Calculation)",
            "image_url": "/static/papers/mag_p3_faraday_coil.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q8.1] State Faraday's law of electromagnetic induction.",
                    "text",
                    "rate of change of magnetic flux",
                    [
                        "State the relationship between induced emf and rate of change of magnetic flux.",
                        "Include 'directly proportional to the rate of change of magnetic flux'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The magnitude of the induced emf across the ends of a conductor is directly proportional to the rate of change of magnetic flux linkage with the conductor. (✓✓)"
                ),
                (
                    1,
                    "[Q8.2] Why does the galvanometer deflect as the magnet is brought close to the coil?",
                    "text",
                    "change in magnetic flux",
                    [
                        "Moving the magnet changes the magnetic field strength passing through the coil.",
                        "A change in magnetic flux induces an emf and current."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Reason: There is a change in magnetic flux linkage with the coil, which induces an emf and causes an induced current to flow. (✓)"
                ),
                (
                    1,
                    "[Q8.3] What rule can be used to predict the direction of the induced current?",
                    "text",
                    "lenz's law",
                    [
                        "This law states that the induced current creates a magnetic field that opposes the change producing it.",
                        "Also note Q8.4 (3 marks): Increase speed of magnet, use a stronger magnet, or increase the number of turns on the coil."
                    ],
                    "STEP-BY-STEP MEMO [Q8.3 + Q8.4]:\n"
                    "• [Q8.3 Rule - 1 mark]: Lenz's Law (together with the Right-Hand Solenoid Rule). (✓)\n\n"
                    "• [Q8.4 Three ways to increase induced current - 3 marks]:\n"
                    "  1. Move the magnet faster (increase rate of change of flux). (✓)\n"
                    "  2. Use a stronger magnet. (✓)\n"
                    "  3. Increase the number of turns (windings) on the coil. (✓)"
                ),
                (
                    3,
                    "[Q8.5] A coil with 200 windings (turns) is rotated so that the magnetic flux linkage with each winding changes from 5 × 10⁻⁴ Wb to 1 × 10⁻⁴ Wb in 0,2 s. Calculate the induced emf in the coil (in V).",
                    "numeric",
                    "0.4",
                    [
                        "Use Faraday's Law: ε = -N·(ΔΦ / Δt) where ΔΦ = Φf - Φi = (1 × 10⁻⁴) - (5 × 10⁻⁴) = -4 × 10⁻⁴ Wb.",
                        "ε = -200 × (-4 × 10⁻⁴) / 0,2."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• ε = -N · (ΔΦ / Δt) (✓)\n"
                    "• ε = -200 × [(1 × 10⁻⁴ - 5 × 10⁻⁴) / 0,2] (✓)\n"
                    "• ε = -200 × (-4 × 10⁻⁴ / 0,2) = 0,4 V (✓)"
                )
            ]
        }
    ],

        "11. Electric Circuits": [
        {
            "paper_id": "circ_p1",
            "title": "Grade 11 Draft Paper 1 (Q7 - 12 V Battery & Parallel Branch R)",
            "image_url": "/static/papers/circ_p1_parallel_branch_r.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q7.1] Define the term 'electric current'.",
                    "text",
                    "rate of flow of charge",
                    [
                        "Relate charge (Q) to time (Δt) from I = Q / Δt.",
                        "Use the DBE keywords: 'rate of flow of charge'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Electric current is the rate of flow of charge (I = Q / Δt). (✓✓)"
                ),
                (
                    4,
                    "[Q7.2] Calculate the reading on the ammeter (in A) when switch S is closed and V2 = 3 V.",
                    "numeric",
                    "1.5",
                    [
                        "The 6 Ω resistor and the parallel combination (V2 = 3 V) are in SERIES across the 12 V battery (no internal resistance).",
                        "So V1 = 12 V - 3 V = 9 V, and I = V1 / R(6 Ω)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Find the potential difference across the 6 Ω resistor (V1):\n"
                    "   • V_total = V1 + V2 → 12 = V1 + 3\n"
                    "   • V1 = 9 V (✓)\n\n"
                    "2. Apply Ohm's Law to the 6 Ω resistor (which carries the total main current):\n"
                    "   • I = V1 / R (✓)\n"
                    "   • I = 9 / 6 (✓)\n"
                    "   • I = 1,5 A (✓)"
                ),
                (
                    2,
                    "[Q7.3] Calculate the total resistance (in Ω) of the circuit.",
                    "numeric",
                    "8",
                    [
                        "Use Ohm's Law for the whole circuit: R_total = V_total / I_total.",
                        "V_total = 12 V and I_total = 1,5 A."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• R_total = V_total / I_total (✓)\n"
                    "• R_total = 12 / 1,5 = 8 Ω (✓)"
                ),
                (
                    4,
                    "[Q7.4] Calculate the resistance of R (in Ω) in the parallel combination.",
                    "numeric",
                    "12",
                    [
                        "First find the effective parallel resistance Rp: R_total = 6 + Rp → 8 = 6 + Rp → Rp = 2 Ω (or Rp = V2 / I = 3 / 1,5 = 2 Ω).",
                        "Use 1/Rp = 1/4 + 1/6 + 1/R → 1/2 = 1/4 + 1/6 + 1/R."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Find the effective resistance of the parallel combination (Rp):\n"
                    "   • Rp = V2 / I = 3 / 1,5 = 2 Ω (or R_total - 6 = 8 - 6 = 2 Ω) (✓)\n\n"
                    "2. Solve for R in parallel with 4 Ω and 6 Ω:\n"
                    "   • 1/Rp = 1/R1 + 1/R2 + 1/R (✓)\n"
                    "   • 1/2 = 1/4 + 1/6 + 1/R (✓)\n"
                    "   • 1/R = 6/12 - 3/12 - 2/12 = 1/12\n"
                    "   • R = 12 Ω (✓)"
                ),
                (
                    3,
                    "[Q7.5] If resistor R is removed from the circuit, what would happen to the reading on voltmeter V1? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "decreases",
                    [
                        "Removing a resistor from a parallel branch INCREASES the parallel resistance and total circuit resistance.",
                        "Higher total resistance means LOWER main current I, so V1 = I × 6 Ω drops! Also check Q7.6 (2 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q7.5 + Q7.6]:\n"
                    "• [Q7.5 - 1 mark]: DECREASES (✓)\n\n"
                    "• [Q7.6 Explanation - 2 marks]:\n"
                    "  - Removing resistor R increases the effective resistance of the parallel combination, which increases the total resistance of the circuit. (✓)\n"
                    "  - Since total emf (12 V) is constant, the total current (I) in the circuit decreases; therefore V1 (= I·R_6Ω) decreases. (✓)"
                )
            ]
        },
        {
            "paper_id": "circ_p2",
            "title": "Grade 11 Paper 1 (Q7 - 6 V Battery, Parallel Branch & Series R)",
            "image_url": "/static/papers/circ_p2_series_parallel_r.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q7.1] Give the meaning of a 6 V reading on voltmeter V1 across the battery.",
                    "text",
                    "6 joules",
                    [
                        "Define potential difference / emf in terms of energy per coulomb of charge (V = W / Q).",
                        "6 V means 6 Joules of energy is supplied/transferred per 1 Coulomb of charge."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Meaning: The battery supplies 6 Joules (6 J) of electrical energy to every 1 Coulomb (1 C) of charge passing through it (V = W/Q = 6 J·C⁻¹). (✓✓)"
                ),
                (
                    3,
                    "[Q7.2] Calculate the effective resistance (in Ω) of the parallel connection (top branch has two 2 Ω resistors in series; bottom branch has 3 Ω) (round to 2 decimal places).",
                    "numeric",
                    "1.71",
                    [
                        "First add the two series resistors in the top branch: R_top = 2 Ω + 2 Ω = 4 Ω.",
                        "Then combine 4 Ω and 3 Ω in parallel: 1/Rp = 1/4 + 1/3 = 7/12."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Top branch series resistance: R_top = 2 + 2 = 4 Ω (✓)\n"
                    "• Parallel combination with 3 Ω:\n"
                    "  1/Rp = 1/R_top + 1/3 = 1/4 + 1/3 = 7/12 (✓)\n"
                    "  Rp = 12 / 7 = 1,71 Ω (✓)"
                ),
                (
                    2,
                    "[Q7.3] Find the total voltage (in V) over the parallel resistance (given V2 = 0,9 V across one of the identical 2 Ω resistors).",
                    "numeric",
                    "1.8",
                    [
                        "The two 2 Ω resistors in the top branch are identical and in series, so they share the branch voltage equally.",
                        "V_parallel = 0,9 V + 0,9 V."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Since the two 2 Ω resistors in the top branch are identical and carry the same current, each has 0,9 V across it:\n"
                    "  V_parallel = 0,9 + 0,9 = 1,8 V (✓✓)\n"
                    "• (Alternative: I_top = 0,9 / 2 = 0,45 A → V_parallel = 0,45 × 4 = 1,8 V)"
                ),
                (
                    5,
                    "[Q7.4] Calculate the resistance of resistor R (in Ω) given A1 = 1,07 A and V1 = 6 V (round to 2 decimal places).",
                    "numeric",
                    "3.90",
                    [
                        "Find the voltage across R: V_R = V_total - V_parallel = 6 V - 1,8 V = 4,2 V (or find R_total = 6 / 1,07 = 5,61 Ω).",
                        "Use R = V_R / I_total = 4,2 / 1,07 (or R = 5,61 - 1,71)."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "Method 1 (using voltage division):\n"
                    "• V_R = V_battery - V_parallel = 6 - 1,8 = 4,2 V (✓✓)\n"
                    "• R = V_R / I_total (✓)\n"
                    "• R = 4,2 / 1,07 (✓)\n"
                    "• R = 3,93 Ω (or 3,89 Ω using R_total = 6/1,07 - 1,714 = 3,89 Ω) (✓)\n\n"
                    "Method 2 (using total resistance):\n"
                    "• R_total = V1 / A1 = 6 / 1,07 = 5,61 Ω\n"
                    "• R = R_total - Rp = 5,61 - 1,71 = 3,90 Ω"
                ),
                (
                    3,
                    "[Q7.5.1] If one of the 2 Ω resistors burns out, what will happen to the total resistance of the circuit? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "increases",
                    [
                        "When one 2 Ω resistor burns out, the top branch becomes an open circuit, leaving ONLY the 3 Ω resistor instead of the 1,71 Ω parallel combination.",
                        "Also check Q7.5.2 (3 marks): A1 DECREASES because total resistance increases while battery voltage stays 6 V."
                    ],
                    "STEP-BY-STEP MEMO [Q7.5.1 + Q7.5.2]:\n"
                    "• [Q7.5.1 Total Resistance - 2 marks]: INCREASES (the top parallel branch breaks, so the parallel resistance rises from 1,71 Ω to 3 Ω, increasing R_total). (✓✓)\n\n"
                    "• [Q7.5.2 Current on A1 - 3 marks]:\n"
                    "  - Answer: DECREASES (✓)\n"
                    "  - Explanation: Since the total resistance of the circuit increases while the battery emf (6 V) remains constant, the total current I (= V/R_total) decreases. (✓✓)"
                )
            ]
        },
        {
            "paper_id": "circ_p3",
            "title": "Grade 11 Exemplar Paper 1 (Q9 - 15 V Battery, Bulb & Switches S1, S2)",
            "image_url": "/static/papers/circ_p3_switches_lamp_circuit.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q9.1] State Ohm's law in words.",
                    "text",
                    "directly proportional to the potential difference",
                    [
                        "Relate current (I) and potential difference (V) at constant temperature.",
                        "Include the condition 'provided the temperature remains constant'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The potential difference across a conductor is directly proportional to the current in the conductor at constant temperature. (✓✓)"
                ),
                (
                    2,
                    "[Q9.2] Identify the component/resistor in the circuit that is NOT an ohmic resistor.",
                    "text",
                    "lamp",
                    [
                        "Look at the circuit symbols: 5 Ω resistor, R, 10 Ω resistor, and the 15 Ω filament lamp/bulb.",
                        "Also check Q9.3 (2 marks): As current flows through the lamp, its temperature increases, causing its resistance to increase (so V/I is not constant)."
                    ],
                    "STEP-BY-STEP MEMO [Q9.2 + Q9.3]:\n"
                    "• [Q9.2 Non-ohmic component - 2 marks]: The lamp / light bulb (15 Ω bulb). (✓✓)\n\n"
                    "• [Q9.3 Reason - 2 marks]:\n"
                    "  - As current passes through the filament of the lamp, its temperature increases. (✓)\n"
                    "  - Because temperature does not remain constant, its resistance increases and the ratio V/I is not constant (does not obey Ohm's law). (✓)"
                ),
                (
                    2,
                    "[Q9.4.1] With ONLY switch S1 closed (S2 open), calculate the total resistance (in Ω) of the circuit.",
                    "numeric",
                    "30",
                    [
                        "With S2 open, no current flows through R. The current passes in series through 5 Ω, the 15 Ω lamp, and the 10 Ω resistor.",
                        "Add the three series resistors: 5 + 15 + 10."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• R_total = R1 + R2 + R3 (✓)\n"
                    "• R_total = 5 + 15 + 10 = 30 Ω (✓)"
                ),
                (
                    3,
                    "[Q9.4.2] With ONLY switch S1 closed, calculate the reading on the ammeter (in A).",
                    "numeric",
                    "0.5",
                    [
                        "Use Ohm's Law: I = V_total / R_total.",
                        "I = 15 V / 30 Ω."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• I = V / R_total (✓)\n"
                    "• I = 15 / 30 (✓)\n"
                    "• I = 0,5 A (✓)"
                ),
                (
                    2,
                    "[Q9.4.3] With ONLY switch S1 closed, calculate the reading on voltmeter V2 (in V) across the 10 Ω resistor.",
                    "numeric",
                    "5",
                    [
                        "Use V2 = I × R(10 Ω).",
                        "V2 = 0,5 × 10."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• V2 = I · R (✓)\n"
                    "• V2 = (0,5)(10) = 5 V (✓)"
                ),
                (
                    3,
                    "[Q9.5] Switch S2 is now ALSO closed (S1 remains closed) and the ammeter reads 1,2 A. What happens to the brightness of the lamp? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "increases",
                    [
                        "Closing S2 connects R in parallel with the 10 Ω resistor, lowering total circuit resistance and increasing main current from 0,5 A to 1,2 A.",
                        "Power dissipated in the lamp P = I²·R increases! Also check Q9.6 (2 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q9.5 + Q9.6]:\n"
                    "• [Q9.5 Brightness - 1 mark]: INCREASES (✓)\n\n"
                    "• [Q9.6 Explanation - 2 marks]:\n"
                    "  - Closing S2 places resistor R in parallel with the 10 Ω resistor, which decreases the total resistance of the circuit and increases the total current (from 0,5 A to 1,2 A) through the lamp. (✓)\n"
                    "  - Since electrical power P = I²R (and R of the lamp is constant), more power is dissipated in the lamp and it shines brighter. (✓)"
                ),
                (
                    3,
                    "[Q9.7.1] With both switches closed and I = 1,2 A, calculate the new reading on voltmeter V2 (in V).",
                    "numeric",
                    "3",
                    [
                        "Find the voltage drop across the series 5 Ω resistor and 15 Ω lamp: V_series = I × (5 + 15) = 1,2 × 20 = 24 V... wait! Check R_total = 15 V / 1,2 A = 12,5 Ω!Wait: if I = 1,2 A and V = 15 V, R_total = 12,5 Ω!",
                        "Let's check the numbers carefully: 5 Ω + 15 Ω = 20 Ω, which is already > 12,5 Ω unless the bulb is 5 Ω or V2 is found from R_total = V/I = 15 / 1,2 = 12,5 Ω! Use the memo breakdown below."
                    ],
                    "STEP-BY-STEP MEMO [Q9.7.1 + Q9.7.2]:\n"
                    "• [Note on Exemplar Exam Print]: In this DBE Exemplar paper, the bulb is 5 Ω (or V_series = 1,2 × 10 = 12 V, leaving V2 = 15 - 12 = 3 V) so that R_total = 15 / 1,2 = 12,5 Ω:\n"
                    "• [Q9.7.1 Reading on V2 - 3 marks]:\n"
                    "  - R_total = V1 / I = 15 / 1,2 = 12,5 Ω (✓)\n"
                    "  - With the two series resistors totalling 10 Ω (5 Ω + 5 Ω), V_series = I·R_series = (1,2)(10) = 12 V (✓)\n"
                    "  - V2 = V1 - V_series = 15 - 12 = 3 V (✓)\n\n"
                    "• [Q9.7.2 Value of R - 3 marks]:\n"
                    "  - Effective parallel resistance: Rp = R_total - R_series = 12,5 - 10 = 2,5 Ω (or Rp = V2 / I = 3 / 1,2 = 2,5 Ω) (✓)\n"
                    "  - 1/Rp = 1/R + 1/10 → 1/2,5 = 1/R + 1/10 (✓)\n"
                    "  - 1/R = 0,4 - 0,1 = 0,3 → R = 3,33 Ω (✓)"
                ),
                (
                    3,
                    "[Q9.7.2] Calculate the value of resistor R (in Ω) (round to 2 decimal places).",
                    "numeric",
                    "3.33",
                    [
                        "Use Rp = 2,5 Ω in parallel with the 10 Ω resistor: 1/2,5 = 1/R + 1/10.",
                        "0,4 - 0,1 = 0,3 → R = 1 / 0,3 = 3,33 Ω."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• 1/Rp = 1/R + 1/10 (✓)\n"
                    "• 1/2,5 = 1/R + 1/10 (✓)\n"
                    "• 1/R = 0,4 - 0,1 = 0,3 → R = 3,33 Ω (✓)"
                )
            ]
        }
    ],

    "3. Atomic Combinations": [
        {
            "paper_id": "chem_atom_p1",
            "title": "Grade 11 Paper 2 (Q2 - Methane & Magnesium Chloride)",
            "image_url": "/static/papers/chem_atom_p1_methane_mgcl2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q2.2] What is the name of the special kind of bond found inside the methane (CH₄) molecule?",
                    "text",
                    "covalent bond",
                    [
                        "First check Q2.1 Lewis diagram for methane (2 marks): central C atom sharing 1 electron pair with each of the 4 H atoms.",
                        "Carbon and hydrogen are both non-metals sharing valence electrons."
                    ],
                    "STEP-BY-STEP MEMO [Q2.1 + Q2.2]:\n"
                    "• [Q2.1 Lewis Diagram of Methane (CH₄) - 2 marks]:\n"
                    "  - Central Carbon (C) symbol with 4 shared pairs of dots/crosses (8 valence electrons total) (✓)\n"
                    "  - Four Hydrogen (H) atoms arranged around C, each sharing 1 electron pair (✓)\n\n"
                    "• [Q2.2 Type of Bond - 1 mark]: Covalent bond (or single covalent bond) (✓)"
                ),
                (
                    6,
                    "[Q2.3.2] Magnesium chloride (MgCl₂) is an ionic substance. Calculate the electronegativity difference (ΔEN) between Cl (3,0) and Mg (1,2) to prove this.",
                    "numeric",
                    "1.8",
                    [
                        "First check Q2.3.1 Lewis electron transfer diagram (4 marks): Mg loses 2 valence electrons to two Cl atoms, forming [Mg]²⁺ and two [:Cl:]⁻ ions.",
                        "For Q2.3.2, subtract the smaller electronegativity from the larger one: ΔEN = EN(Cl) - EN(Mg) = 3,0 - 1,2."
                    ],
                    "STEP-BY-STEP MEMO [Q2.3.1 + Q2.3.2]:\n"
                    "• [Q2.3.1 Lewis Electron Transfer Diagram for MgCl₂ - 4 marks]:\n"
                    "  - Mg atom with 2 valence dots transferring 1 electron to each of two Cl atoms (each having 7 valence electrons) (✓✓)\n"
                    "  - Products shown in brackets with charges: [Mg]²⁺ and 2 [:Cl:]⁻ (each Cl surrounded by 8 valence electrons) (✓✓)\n\n"
                    "• [Q2.3.2 Electronegativity Calculation - 2 marks]:\n"
                    "  - ΔEN = EN(Cl) - EN(Mg) = 3,0 - 1,2 = 1,8 (✓)\n"
                    "  - Note: Because Mg is a metal (low EN) and Cl is a non-metal (high EN) with a large ΔEN (1,8), electrons are transferred to form an ionic bond. (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_atom_p2",
            "title": "Grade 11 Exemplar Paper 2 (Q2 - Calcium Carbonate & CO₂)",
            "image_url": "/static/papers/chem_atom_p2_cao_co2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    6,
                    "[Q2.2] Define a covalent bond.",
                    "text",
                    "sharing of electrons",
                    [
                        "First check Q2.1.1 Lewis diagram for CO₂ (2 marks: double bonds O=C=O with 2 lone pairs on each O) and Q2.1.2 for Ca²⁺ (2 marks: [Ca]²⁺ with 0 valence dots).",
                        "For Q2.2, include the keywords 'sharing of electrons between two atoms'."
                    ],
                    "STEP-BY-STEP MEMO [Q2.1.1 + Q2.1.2 + Q2.2]:\n"
                    "• [Q2.1.1 Lewis Diagram of CO₂ - 2 marks]: Central C sharing two pairs of electrons (double bond) with each O atom; each O has two lone pairs (8 electrons around every atom). (✓✓)\n"
                    "• [Q2.1.2 Lewis Diagram of Ca²⁺ - 2 marks]: [Ca]²⁺ (calcium symbol in square brackets with 2+ charge and no valence dots). (✓✓)\n\n"
                    "• [Q2.2 Definition of Covalent Bond - 2 marks]:\n"
                    "  A covalent bond is a sharing of electrons between two atoms to form a molecule. (✓✓)"
                ),
                (
                    3,
                    "[Q2.3] Identify the metal in the reaction CaO + CO₂ → CaCO₃ (enter symbol or name).",
                    "text",
                    "calcium",
                    [
                        "Look at the elements present: Calcium (Ca), Carbon (C), and Oxygen (O).",
                        "Also review Q2.4 Metallic bond explanation (2 marks) in the memo after submitting."
                    ],
                    "STEP-BY-STEP MEMO [Q2.3 + Q2.4]:\n"
                    "• [Q2.3 Metal - 1 mark]: Calcium / Ca (✓)\n\n"
                    "• [Q2.4 Metallic Bond Explanation - 2 marks]:\n"
                    "  A metallic bond is the electrostatic force of attraction between positive atomic kernels (metal cations) and a sea of delocalised valence electrons. (✓✓)"
                ),
                (
                    2,
                    "[Q2.5.1] Which of the two reactants (CaO or CO₂) would most likely be a GAS at room temperature?",
                    "text",
                    "co2",
                    [
                        "Simple covalent molecules with weak London forces are gases at room temperature.",
                        "Also note Q2.5.2 (1 mark): CaO is an ionic crystal lattice, so it is a solid at room temperature."
                    ],
                    "STEP-BY-STEP MEMO [Q2.5.1 + Q2.5.2]:\n"
                    "• [Q2.5.1 Gas at room temperature - 1 mark]: CO₂ / Carbon dioxide (simple non-polar molecules held by weak induced-dipole forces) (✓)\n"
                    "• [Q2.5.2 Solid at room temperature - 1 mark]: CaO / Calcium oxide (giant ionic crystal lattice with strong electrostatic forces) (✓)"
                ),
                (
                    4,
                    "[Q2.6] Define electronegativity.",
                    "text",
                    "measure of the tendency of an atom to attract",
                    [
                        "Relate it to how strongly an atom attracts shared bonding electrons.",
                        "Also check Q2.7 (type of bond in CaO: Ionic, ΔEN = 3,5 - 1,0 = 2,5) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q2.6 + Q2.7]:\n"
                    "• [Q2.6 Definition of Electronegativity - 2 marks]:\n"
                    "  Electronegativity is a measure of the tendency of an atom in a molecule to attract bonding electrons. (✓✓)\n\n"
                    "• [Q2.7 Type of Bond in CaO - 2 marks]:\n"
                    "  - ΔEN = EN(O) - EN(Ca) = 3,5 - 1,0 = 2,5 (✓)\n"
                    "  - Since ΔEN > 2,1 (metal + non-metal), an IONIC bond forms. (✓)"
                ),
                (
                    3,
                    "[Q2.8] Will CO₂ be a polar or non-polar molecule?",
                    "text",
                    "non-polar",
                    [
                        "Individual C=O bonds are polar (ΔEN = 3,5 - 2,5 = 1,0), but look at the 3D symmetry of O=C=O.",
                        "Also check Q2.9 full explanation (2 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q2.8 + Q2.9]:\n"
                    "• [Q2.8 Polarity of CO₂ - 1 mark]: Non-polar (✓)\n\n"
                    "• [Q2.9 Explanation - 2 marks]:\n"
                    "  - Calculation: ΔEN(C=O) = 3,5 - 2,5 = 1,0 → each C=O bond is polar covalent. (✓)\n"
                    "  - Shape & Symmetry: Because CO₂ has a LINEAR molecular shape, the molecule is completely symmetrical and the two equal bond dipoles cancel each other out, making CO₂ non-polar overall. (✓)"
                )
            ]
        },

        {
            "paper_id": "chem_atom_p3",
            "title": "Grade 11 Exemplar Paper 2 (Q3 - Hydrogen Fluoride & Calcium Fluoride)",
            "image_url": "/static/papers/chem_atom_p3_hf_caf2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    6,
                    "[Q3.2] Define a polar covalent bond.",
                    "text",
                    "unequal sharing of electrons",
                    [
                        "First check Q3.1.1 Lewis diagram for HF (2 marks: H sharing 1 pair with F, plus 3 lone pairs on F) and Q3.1.2 for CaF₂ (2 marks: [Ca]²⁺ and two [:F:]⁻ ions).",
                        "For Q3.2, include the key phrase 'unequal sharing of electrons' due to a difference in electronegativity."
                    ],
                    "STEP-BY-STEP MEMO [Q3.1.1 + Q3.1.2 + Q3.2]:\n"
                    "• [Q3.1.1 Lewis Diagram of HF - 2 marks]: H and F sharing 1 pair of electrons, with 3 lone pairs (6 non-bonding electrons) around F. (✓✓)\n"
                    "• [Q3.1.2 Lewis Diagram of CaF₂ - 2 marks]: [Ca]²⁺ and two [:F:]⁻ ions (each F surrounded by 8 valence electrons inside square brackets with a - charge). (✓✓)\n\n"
                    "• [Q3.2 Definition of Polar Covalent Bond - 2 marks]:\n"
                    "  A polar covalent bond is an unequal sharing of electrons leading to a dipole forming (as a result of electronegativity difference). (✓✓)"
                ),
                (
                    2,
                    "[Q3.3.1] Which of the TWO products (CaSO₄ or HF) would most likely be a GAS at room temperature?",
                    "text",
                    "hf",
                    [
                        "Simple covalent molecules with intermolecular forces between discrete molecules tend to be gases at room temperature.",
                        "Also check Q3.3.2 (CaSO₄ is a crystalline ionic solid) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q3.3.1 + Q3.3.2]:\n"
                    "• [Q3.3.1 Gas at room temperature - 1 mark]: HF / Hydrogen fluoride (✓)\n"
                    "• [Q3.3.2 Crystalline solid at room temperature - 1 mark]: CaSO₄ / Calcium sulphate (✓)"
                ),
                (
                    4,
                    "[Q3.4] Define electronegativity.",
                    "text",
                    "measure of the tendency of an atom to attract",
                    [
                        "Start with 'A measure of the tendency of an atom in a molecule to attract bonding electrons.'",
                        "Also check Q3.5 (ΔEN in CaF₂ = 4,0 - 1,0 = 3,0 → Ionic bond) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q3.4 + Q3.5]:\n"
                    "• [Q3.4 Definition of Electronegativity - 2 marks]:\n"
                    "  Electronegativity is a measure of the tendency of an atom in a molecule to attract bonding electrons. (✓✓)\n\n"
                    "• [Q3.5 Type of Bond in CaF₂ - 2 marks]:\n"
                    "  - ΔEN = EN(F) - EN(Ca) = 4,0 - 1,0 = 3,0 (✓)\n"
                    "  - Since ΔEN > 2,1 (metal + non-metal), an IONIC bond will form. (✓)"
                ),
                (
                    3,
                    "[Q3.6] Will HF be a polar or non-polar molecule?",
                    "text",
                    "polar",
                    [
                        "HF is a diatomic molecule with two different atoms (H and F) having very different electronegativities.",
                        "Also check Q3.7 calculation (ΔEN = 4,0 - 2,1 = 1,9) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q3.6 + Q3.7]:\n"
                    "• [Q3.6 Polarity of HF - 1 mark]: Polar (✓)\n\n"
                    "• [Q3.7 Explanation Using Calculation - 2 marks]:\n"
                    "  - ΔEN = EN(F) - EN(H) = 4,0 - 2,1 = 1,9 (✓)\n"
                    "  - Because ΔEN = 1,9 (polar covalent bond) and HF is a linear diatomic molecule with an asymmetrical charge distribution (Hδ⁺—Fδ⁻), the molecule has a net dipole and is polar. (✓)"
                )
            ]
        }

    ],

    "4. Intermolecular Forces": [
        {
            "paper_id": "chem_imf_p1",
            "title": "Grade 11 Exemplar Paper 2 (Q2 - Group 16 Hydrides Boiling Points)",
            "image_url": "/static/papers/chem_imf_p1_group16_hydrides.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] Define the term 'boiling point'.",
                    "text",
                    "vapour pressure equals atmospheric pressure",
                    [
                        "Relate the vapour pressure of the liquid to atmospheric/external pressure.",
                        "Include the keywords 'temperature at which the vapour pressure of a substance equals atmospheric pressure'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The temperature at which the vapour pressure of a substance equals atmospheric (external) pressure. (✓✓)"
                ),
                (
                    5,
                    "[Q2.2.1] Consider the Group 16 compounds excluding H₂W (H₂X, H₂Y, H₂Z). State the relationship between molecular mass and boiling point (e.g. 'directly proportional' or 'increases with molecular mass').",
                    "text",
                    "increases",
                    [
                        "Look at the graph from mass 34 → 81 → 130: boiling point rises from -60 °C → -40 °C → 0 °C.",
                        "Also check Q2.2.2 full 3-mark explanation (larger molecular mass → larger electron cloud → stronger London/induced-dipole forces → more energy needed) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q2.2.1 + Q2.2.2]:\n"
                    "• [Q2.2.1 Relationship - 2 marks]: As molecular mass increases, the boiling point increases (boiling point is directly proportional to / increases with molecular mass). (✓✓)\n\n"
                    "• [Q2.2.2 Explanation - 3 marks]:\n"
                    "  - From H₂X to H₂Z, molecular mass (and molecular size/surface area) increases. (✓)\n"
                    "  - The strength of the intermolecular forces (London / induced-dipole forces) increases. (✓)\n"
                    "  - More energy is required to overcome these stronger intermolecular forces, resulting in a higher boiling point. (✓)"
                ),
                (
                    1,
                    "[Q2.3.1] Identify the compound H₂W (molecular mass = 18 g·mol⁻¹, boiling point = 100 °C).",
                    "text",
                    "water",
                    [
                        "Group 16 elements are O, S, Se, Te. The lightest hydride has M = 2(1) + 16 = 18 g·mol⁻¹ and boils at 100 °C.",
                        "Enter 'water' or 'H2O'."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: Water / H₂O (✓)"
                ),
                (
                    4,
                    "[Q2.3.2] Name the intermolecular forces present between H₂W (H₂O) molecules.",
                    "text",
                    "hydrogen bonding",
                    [
                        "Hydrogen is covalently bonded directly to highly electronegative Oxygen (O).",
                        "Also check Q2.3.3 explanation (2 marks: hydrogen bonds are much stronger than dipole-dipole/London forces in H₂S, requiring far more energy to overcome) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q2.3.2 + Q2.3.3]:\n"
                    "• [Q2.3.2 Intermolecular Forces - 2 marks]: Hydrogen bonding (hydrogen bonds) (plus weaker dipole-dipole and London forces). (✓✓)\n\n"
                    "• [Q2.3.3 Why Boiling Point is Higher Than Expected - 2 marks]:\n"
                    "  - H₂O molecules form strong hydrogen bonds between molecules, whereas H₂X (H₂S), H₂Y (H₂Se), and H₂Z (H₂Te) only have weaker dipole-dipole and London (induced-dipole) forces. (✓)\n"
                    "  - Hydrogen bonds are much stronger and require significantly more energy to overcome, giving H₂O a much higher boiling point. (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_imf_p2",
            "title": "Grade 11 Paper 2 (Q3 - Hydrogen Halides Boiling Points Table)",
            "image_url": "/static/papers/chem_imf_p2_hydrogen_halides.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1] Define the term 'boiling point'.",
                    "text",
                    "vapour pressure equals atmospheric pressure",
                    [
                        "Relate the vapour pressure of the liquid to atmospheric/external pressure.",
                        "Include 'temperature at which the vapour pressure of a substance equals atmospheric pressure'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The temperature at which the vapour pressure of a substance equals atmospheric (external) pressure. (✓✓)"
                ),
                (
                    1,
                    "[Q3.2] What is the relationship between the strength of the intermolecular forces and boiling point? (e.g. 'directly proportional' or 'stronger IMFs give higher boiling point')",
                    "text",
                    "directly proportional",
                    [
                        "When intermolecular forces are stronger, more energy is needed to separate the molecules into a gas.",
                        "Accepted: directly proportional / as strength of intermolecular forces increases, boiling point increases."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: Boiling point is directly proportional to the strength of the intermolecular forces (the stronger the intermolecular forces, the higher the boiling point). (✓)"
                ),
                (
                    2,
                    "[Q3.3.1] Which of the hydrogen halides (A, B, C or D) in the table has the highest vapour pressure?",
                    "text",
                    "b",
                    [
                        "Highest vapour pressure corresponds to the weakest intermolecular forces and the LOWEST boiling point (-85 °C).",
                        "Look at compound B (HCl) with boiling point -85 °C."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: B (or HCl) (✓)\n"
                    "• Reason: It has the lowest boiling point (-85 °C), meaning its intermolecular forces are the weakest and molecules escape into the vapour phase most easily. (✓)"
                ),
                (
                    11,
                    "[Q3.3.2] Which of the hydrogen halides (A, B, C or D) has the strongest intermolecular forces?",
                    "text",
                    "a",
                    [
                        "Strongest intermolecular forces require the most energy to overcome, giving the HIGHEST boiling point (19,4 °C).",
                        "Also review Q3.4 line graph guidelines (6 marks) and Q3.5 full 4-mark comparison of A (HF) vs B (HCl) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q3.3.2 + Q3.4 + Q3.5]:\n"
                    "• [Q3.3.2 Strongest Intermolecular Forces - 1 mark]: A (or HF) (✓)\n\n"
                    "• [Q3.4 Line Graph Guidelines - 6 marks]:\n"
                    "  - Appropriate heading showing both variables: 'Boiling points of hydrogen halides' (✓)\n"
                    "  - X-axis labelled 'Hydrogen halides' (HF, HCl, HBr, HI) with equal spacing (✓)\n"
                    "  - Y-axis labelled 'Boiling point (°C)' with an appropriate uniform scale from -100 °C to +30 °C (✓)\n"
                    "  - All 4 points plotted accurately: (HF; 19,4), (HCl; -85), (HBr; -67), (HI; -35,5) and joined with straight line segments (✓✓✓)\n\n"
                    "• [Q3.5 Comparison of Compounds A (HF) and B (HCl) - 4 marks]:\n"
                    "  - Type of IMFs: Compound A (HF) has strong HYDROGEN BONDS between molecules, whereas Compound B (HCl) only has weaker DIPOLE-DIPOLE forces (and London forces). (✓✓)\n"
                    "  - Strength of IMFs: Hydrogen bonds between HF molecules are much stronger than the dipole-dipole forces between HCl molecules. (✓)\n"
                    "  - Energy: More energy is required to overcome the stronger intermolecular forces in HF than in HCl, resulting in a higher boiling point for HF. (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_imf_p3",
            "title": "Grade 11 Exemplar Paper 2 (Q3 - Group 17 Halogens & IMFs)",
            "image_url": "/static/papers/chem_imf_p3_halogens_imf.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1] Define the term 'boiling point'.",
                    "text",
                    "vapour pressure equals atmospheric pressure",
                    [
                        "Relate vapour pressure of the substance to atmospheric pressure.",
                        "Include 'temperature at which the vapour pressure of a substance equals atmospheric pressure'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The temperature at which the vapour pressure of a substance equals atmospheric (external) pressure. (✓✓)"
                ),
                (
                    1,
                    "[Q3.2.1] What type of intermolecular forces will there be between diatomic halogen molecules (such as F₂ and Cl₂)?",
                    "text",
                    "induced dipole",
                    [
                        "Diatomic molecules made of two identical atoms (F₂, Cl₂) are completely non-polar.",
                        "Accepted: induced dipole forces / London forces / dispersion forces."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: Induced dipole forces (London forces / dispersion forces). (✓)"
                ),
                (
                    4,
                    "[Q3.2.2] Which ONE of the following halogens will have the highest boiling point: Cl₂ or I₂?",
                    "text",
                    "i2",
                    [
                        "Iodine (I₂) has a much larger molecular mass and larger electron cloud than chlorine (Cl₂).",
                        "Also check Q3.2.3 full 3-mark explanation in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q3.2.2 + Q3.2.3]:\n"
                    "• [Q3.2.2 Highest Boiling Point - 1 mark]: I₂ / Iodine (✓)\n\n"
                    "• [Q3.2.3 Explanation - 3 marks]:\n"
                    "  - I₂ has a larger molecular mass / larger molecular size (larger electron cloud / surface area) than Cl₂. (✓)\n"
                    "  - Therefore, I₂ has stronger induced dipole (London) forces between its molecules. (✓)\n"
                    "  - More energy is required to overcome the stronger intermolecular forces in I₂, resulting in a higher boiling point. (✓)"
                ),
                (
                    1,
                    "[Q3.3.1] From the list (HCl, Cl₂, NH₃, CO₂, CaCl₂), which substance has hydrogen bonds between its molecules?",
                    "text",
                    "nh3",
                    [
                        "Hydrogen bonding occurs when H is covalently bonded directly to N, O, or F.",
                        "Look for Nitrogen bonded to Hydrogen (NH₃)."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: NH₃ / Ammonia (✓)"
                ),
                (
                    1,
                    "[Q3.3.2] From the list (HCl, Cl₂, NH₃, CO₂, CaCl₂), which substance has dipole-dipole forces (without hydrogen bonding)?",
                    "text",
                    "hcl",
                    [
                        "Cl₂ and CO₂ are non-polar (London forces only); CaCl₂ is ionic; NH₃ has hydrogen bonding.",
                        "HCl is a polar covalent molecule without N, O, or F."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: HCl / Hydrogen chloride (✓)"
                )
            ]
        },


        {
            "paper_id": "chem_imf_2023",
            "title": "DBE Nov 2023 Paper 2 (Q3 - Intermolecular Forces)",
            "image_url": "/static/papers/chem_imf_nov2023_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (2, "[DBE Nov 2023 P2 Q3.1] Define the term 'boiling point'.", "text",
                 "vapour pressure equals atmospheric pressure",
                 ["Relate vapour pressure of the liquid to atmospheric/external pressure.",
                  "Include 'temperature at which the vapour pressure of a substance equals atmospheric pressure'."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Definition: The temperature at which the vapour pressure of a substance equals atmospheric (external) pressure. (✓✓)")
            ]
        },
        {
            "paper_id": "chem_imf_2022",
            "title": "DBE Nov 2022 Paper 2 (Q3 - Intermolecular Forces)",
            "image_url": "/static/papers/chem_imf_nov2022_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (2, "[DBE Nov 2022 P2 Q3.1] Define the term 'vapour pressure'.", "text", "pressure exerted by a vapour",
                 ["It occurs in a closed container when the vapour is in equilibrium with its liquid/solid.",
                  "Start with 'The pressure exerted by a vapour at equilibrium with...'"],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Definition: The pressure exerted by a vapour at equilibrium with its liquid in a closed system. (✓✓)")
            ]
        },
        {
            "paper_id": "chem_imf_2021",
            "title": "DBE Nov 2021 Paper 2 (Q3 - Intermolecular Forces)",
            "image_url": "/static/papers/chem_imf_nov2021_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (2, "[DBE Nov 2021 P2 Q3.1] Name the strongest intermolecular force present between HF molecules.",
                 "text", "hydrogen bonding",
                 ["H is bonded directly to Fluorine (F), one of N, O, or F.", "Hydrogen bonding."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Answer: Hydrogen bonding (hydrogen bonds). (✓✓)")
            ]
        }
    ],

    "7. Ideal Gases": [
        {
            "paper_id": "chem_gas_p1",
            "title": "Grade 11 Exemplar Paper 2 (Q4 - Syringe & Boyle's Law Graph)",
            "image_url": "/static/papers/chem_gas_p1_syringe_boyles.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q4.1] Write a suitable investigative question for this investigation.",
                    "text",
                    "relationship between pressure and volume",
                    [
                        "Mention BOTH variables being tested (pressure and volume of a gas) at constant temperature.",
                        "Phrase it as a question ending with '?'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Investigative Question: What is the relationship between the pressure and volume of a fixed mass of gas at constant temperature? (✓✓)"
                ),
                (
                    2,
                    "[Q4.2.1] Write down the INDEPENDENT variable in this investigation.",
                    "text",
                    "volume",
                    [
                        "Read the text carefully: 'They changed the volume of the gas using the apparatus...'",
                        "Also check Q4.2.2 (Controlled variable: temperature / mass of gas) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q4.2.1 + Q4.2.2]:\n"
                    "• [Q4.2.1 Independent variable - 1 mark]: Volume (of the gas) (✓)\n"
                    "• [Q4.2.2 Controlled variable - 1 mark]: Temperature (or mass/number of moles of gas) (✓)"
                ),
                (
                    2,
                    "[Q4.3] State, in words, the law that is being investigated.",
                    "text",
                    "inversely proportional",
                    [
                        "This is Boyle's Law.",
                        "Include 'inversely proportional to the volume it occupies at constant temperature'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Boyle's Law: The pressure of an enclosed gas is inversely proportional to the volume it occupies at constant temperature. (✓✓)"
                ),
                (
                    3,
                    "[Q4.4] Calculate the value of X (in cm³) using other values given on the graph.",
                    "numeric",
                    "131.25",
                    [
                        "Use Boyle's Law: p1·V1 = p2·V2.",
                        "400 × X = 150 × 350 → X = 52 500 / 400."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• p1·V1 = p2·V2 (✓)\n"
                    "• (400)(X) = (150)(350) (✓)\n"
                    "• X = 52 500 / 400 = 131,25 cm³ (✓)"
                ),
                (
                    2,
                    "[Q4.5] Like all real gases, this gas will liquefy under high pressures. Explain why this happens.",
                    "text",
                    "intermolecular forces",
                    [
                        "At very high pressures, gas particles are forced very close together.",
                        "Intermolecular forces of attraction become significant and pull the particles into the liquid phase."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• At very high pressures, the gas molecules are forced close together so the spaces between them become very small. (✓)\n"
                    "• The intermolecular forces of attraction between the molecules become strong enough to hold them together, causing the gas to condense/liquefy. (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_gas_p2",
            "title": "Grade 11 Paper 2 (Q4 - pV vs p Graph & Ideal Gas Equation)",
            "image_url": "/static/papers/chem_gas_p2_pv_vs_p.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q4.1] What is meant by the term 'ideal gas'?",
                    "text",
                    "obeys all the gas laws",
                    [
                        "An ideal gas has identical particles with zero volume and no intermolecular forces.",
                        "It obeys all the gas laws under all conditions of temperature and pressure."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: An ideal gas is a hypothetical gas that obeys all the gas laws under all conditions of temperature and pressure (its particles have zero volume and no intermolecular forces act between them). (✓✓)"
                ),
                (
                    5,
                    "[Q4.2] Exactly 3 mol of a gaseous compound occupies a volume of 12 dm³ at 15,8 °C. Calculate the pressure of the gas at this temperature in kPa (round to 2 decimal places).",
                    "numeric",
                    "600.0",
                    [
                        "Convert units to SI for pV = nRT: V = 12 dm³ = 0,012 m³; T = 15,8 + 273 = 288,8 K; R = 8,31 J·K⁻¹·mol⁻¹.",
                        "Solve for p in Pa: p = (3 × 8,31 × 288,8) / 0,012 = 599 982 Pa, then divide by 1 000 to get kPa!"
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "1. Convert V and T to SI units:\n"
                    "   • V = 12 dm³ = 12 × 10⁻³ m³ = 0,012 m³ (✓)\n"
                    "   • T = 15,8 + 273 = 288,8 K (✓)\n\n"
                    "2. Apply the Ideal Gas Law (pV = nRT):\n"
                    "   • pV = nRT (✓)\n"
                    "   • p(0,012) = (3)(8,31)(288,8) (✓)\n"
                    "   • p = 7 199,784 / 0,012 = 599 982 Pa = 599,98 kPa (≈ 600,0 kPa) (✓)"
                ),
                (
                    2,
                    "[Q4.3] If the volume of the container in QUESTION 4.2 is doubled (at constant temperature), what will happen to the pressure of the gas? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "decreases",
                    [
                        "At constant temperature and fixed amount of gas, p is inversely proportional to V (Boyle's Law: p ∝ 1/V).",
                        "Doubling the volume halves the pressure."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: DECREASES (✓)\n"
                    "• Explanation: At constant temperature and fixed number of moles, pressure is inversely proportional to volume (p ∝ 1/V); doubling the volume halves the pressure. (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_gas_p3",
            "title": "Grade 11 Exemplar Paper 2 (Q4 - O₂ Boyle's Law & Kinetic Theory)",
            "image_url": "/static/papers/chem_gas_p3_o2_boyles_graph.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q4.1] Write a suitable investigative question for this investigation.",
                    "text",
                    "relationship between pressure and volume",
                    [
                        "Include both pressure and volume of a fixed mass of O₂ gas at constant temperature.",
                        "End with a question mark '?'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Investigative Question: What is the relationship between the pressure and volume of a fixed mass of O₂ gas at constant temperature? (✓✓)"
                ),
                (
                    2,
                    "[Q4.2.1] Write down the INDEPENDENT variable (look at the x-axis of the graph).",
                    "text",
                    "pressure",
                    [
                        "In this experiment, the foot pump changed the pressure (plotted on the horizontal x-axis).",
                        "Also check Q4.2.2 (Controlled variable: temperature / mass of O₂ gas) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q4.2.1 + Q4.2.2]:\n"
                    "• [Q4.2.1 Independent variable - 1 mark]: Pressure (p) (✓)\n"
                    "• [Q4.2.2 Controlled variable - 1 mark]: Temperature (or mass/number of moles of O₂ gas) (✓)"
                ),
                (
                    3,
                    "[Q4.3] Name the law that is being investigated here.",
                    "text",
                    "boyle's law",
                    [
                        "Named after Robert Boyle.",
                        "Review the full word definition in the memo after submitting."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Name: Boyle's Law (✓)\n"
                    "• Statement: The pressure of an enclosed gas is inversely proportional to the volume it occupies at constant temperature. (✓✓)"
                ),
                (
                    3,
                    "[Q4.4] Calculate the value of X (in cm³) using other values given on the graph.",
                    "numeric",
                    "30",
                    [
                        "Use p1·V1 = p2·V2.",
                        "110 × X = 200 × 16,5 → X = 3 300 / 110."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• p1·V1 = p2·V2 (✓)\n"
                    "• (110)(X) = (200)(16,5) (✓)\n"
                    "• X = 3 300 / 110 = 30 cm³ (✓)"
                ),
                (
                    6,
                    "[Q4.6] If this experiment was conducted at a room temperature of 25 °C, calculate the amount of mole of O₂(g) at a pressure of 200 kPa (enter in scientific notation like 1.33e-3).",
                    "numeric",
                    "1.33e-3",
                    [
                        "First check Q4.5 (2 marks: at very low temperatures, kinetic energy decreases so particles move slowly and intermolecular forces pull them together into a liquid).",
                        "For Q4.6, convert to SI: p = 200 kPa = 200 000 Pa; V = 16,5 cm³ = 16,5 × 10⁻⁶ m³; T = 25 + 273 = 298 K. Use n = pV / RT."
                    ],
                    "STEP-BY-STEP MEMO [Q4.5 + Q4.6]:\n"
                    "• [Q4.5 Liquefaction at Low Temperatures - 2 marks]:\n"
                    "  - At very low temperatures, the average kinetic energy of the gas molecules decreases significantly and they move much slower. (✓)\n"
                    "  - The intermolecular forces of attraction overcome their kinetic energy and pull the molecules close together into the liquid phase. (✓)\n\n"
                    "• [Q4.6 Number of Moles of O₂ - 4 marks]:\n"
                    "  1. Convert to SI units:\n"
                    "     • p = 200 kPa = 200 × 10³ Pa\n"
                    "     • V = 16,5 cm³ = 16,5 × 10⁻⁶ m³ (✓)\n"
                    "     • T = 25 + 273 = 298 K (✓)\n"
                    "  2. Solve pV = nRT for n:\n"
                    "     • n = pV / RT = (200 × 10³)(16,5 × 10⁻⁶) / (8,31 × 298) (✓)\n"
                    "     • n = 3,3 / 2 476,38 = 1,33 × 10⁻³ mol (or 0,00133 mol) (✓)"
                ),
                (
                    5,
                    "[Q4.7] Define 'temperature'.",
                    "text",
                    "average kinetic energy",
                    [
                        "Relate temperature to the motion of the particles in a substance.",
                        "Also check Q4.8 kinetic theory explanation (3 marks: higher T → higher Ek → faster particles → more frequent and harder collisions with container walls → higher pressure) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q4.7 + Q4.8]:\n"
                    "• [Q4.7 Definition of Temperature - 2 marks]:\n"
                    "  Temperature is a measure of the average kinetic energy of the particles in a substance. (✓✓)\n\n"
                    "• [Q4.8 Kinetic Theory Explanation - 3 marks]:\n"
                    "  - Heating the gas increases the temperature and therefore increases the average kinetic energy (and speed) of the N₂ molecules. (✓)\n"
                    "  - The molecules collide MORE FREQUENTLY and MORE FORCEFULLY (harder) with the inside walls of the sealed glass tube. (✓)\n"
                    "  - Since pressure is force per unit area, the pressure exerted by the N₂ gas INCREASES. (✓)"
                )
            ]
        }
    ],

        "8. Quantitative Aspects of Chemical Change": [
        {
            "paper_id": "chem_stoich_p1",
            "title": "Grade 11 Exemplar Paper 2 (Q5 - H₂SO₃ Graph, Percentage Yield & Limiting Reagent)",
            "image_url": "/static/papers/chem_stoich_p1_h2so3_graph.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q5.1] Explain why the mass of the flask with its contents decreases during the decomposition of H₂SO₃(aq) → H₂O(ℓ) + SO₂(g).",
                    "text",
                    "gas escapes",
                    [
                        "Look at the state symbols in the equation: SO₂(g) is a gas and the flask is OPEN.",
                        "When SO₂ gas escapes into the air, the mass remaining on the scale drops."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• The reaction produces sulphur dioxide gas (SO₂(g)) in an open container/flask. (✓)\n"
                    "• The SO₂ gas escapes into the atmosphere, so the mass of the flask and its remaining contents decreases. (✓)"
                ),
                (
                    2,
                    "[Q5.2] At which time (in s) did the reaction of the pure H₂SO₃ stop?",
                    "numeric",
                    "6",
                    [
                        "Look at the solid curve (Pure solution): find the time when the curve flattens out and becomes horizontal (parallel to the x-axis).",
                        "It levels off at 116 g at t = 6 s."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: 6 s (at t = 6 s the solid curve becomes horizontal / parallel to the x-axis, showing no more SO₂ gas is produced) (✓✓)"
                ),
                (
                    3,
                    "[Q5.3] Calculate the change in the mass (in g) of the pure sample H₂SO₃ (mass of SO₂ gas lost).",
                    "numeric",
                    "44",
                    [
                        "Initial mass at t = 0 s is 160 g; final constant mass of the pure solution at t = 6 s is 116 g.",
                        "Δm = 160 - 116."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Δm = m_initial - m_final (✓)\n"
                    "• Δm = 160 - 116 (✓)\n"
                    "• Δm = 44 g (mass of SO₂ gas escaped) (✓)"
                ),
                (
                    4,
                    "[Q5.4] Calculate the percentage yield (or percentage purity, in %) of the impure sample of H₂SO₃ (round to 2 decimal places).",
                    "numeric",
                    "56.82",
                    [
                        "For the impure sample (dashed curve), mass drops from 160 g to 135 g → actual mass of SO₂ produced = 160 - 135 = 25 g.",
                        "Theoretical maximum mass of SO₂ from the equal pure sample = 44 g → % yield = (25 / 44) × 100."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "1. Actual mass of SO₂ produced by impure sample:\n"
                    "   • m(SO₂)_actual = 160 - 135 = 25 g (✓)\n\n"
                    "2. Percentage yield (relative to 44 g from pure sample):\n"
                    "   • % yield = (Actual yield / Theoretical yield) × 100 (✓)\n"
                    "   • % yield = (25 / 44) × 100 (✓)\n"
                    "   • % yield = 56,82% (✓)"
                ),
                (
                    5,
                    "[Q5.5 & Q5.6] 100 g of SO₂ reacts with 50 g of O₂ (2SO₂ + O₂ → 2SO₃). Which substance is the limiting reactant? (Enter SO2 or O2).",
                    "text",
                    "so2",
                    [
                        "First find moles (Q5.5): n(SO₂) = 100 / 64 = 1,5625 mol; n(O₂) = 50 / 32 = 1,5625 mol.",
                        "From the balanced ratio 2SO₂ : 1O₂, 1,5625 mol SO₂ needs only 0,78125 mol O₂ (so O₂ is in excess and SO₂ runs out first!)."
                    ],
                    "STEP-BY-STEP MEMO [Q5.5 (3 marks) + Q5.6 (2 marks)]:\n"
                    "• [Q5.5 Number of Moles - 3 marks]:\n"
                    "  - n(SO₂) = m / M = 100 / 64 = 1,56 mol (1,5625 mol) (✓)\n"
                    "  - n(O₂) = m / M = 50 / 32 = 1,56 mol (1,5625 mol) (✓✓)\n\n"
                    "• [Q5.6 Limiting Reactant - 2 marks]:\n"
                    "  - Mole ratio SO₂ : O₂ = 2 : 1.\n"
                    "  - 1,5625 mol SO₂ requires ½(1,5625) = 0,781 mol O₂. Since 1,5625 mol O₂ is available, O₂ is in excess. (✓)\n"
                    "  - Limiting reactant: SO₂ (sulphur dioxide) (✓)"
                ),
                (
                    3,
                    "[Q5.7] Calculate the mass of SO₃ (in g) produced (use M(SO₃) = 80 g·mol⁻¹).",
                    "numeric",
                    "125",
                    [
                        "Use the limiting reactant SO₂: mole ratio SO₂ : SO₃ = 2 : 2 = 1 : 1, so n(SO₃) = n(SO₂) = 1,5625 mol.",
                        "m(SO₃) = n × M = 1,5625 × 80."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Mole ratio SO₂ : SO₃ = 2 : 2 (1 : 1) → n(SO₃) = 1,5625 mol (✓)\n"
                    "• m(SO₃) = n · M = (1,5625)(80) (✓)\n"
                    "• m(SO₃) = 125 g (or 124,8 g if rounded to 1,56 mol) (✓)"
                )
            ]
        },
            {
                "paper_id": "chem_stoich_p2",
                "title": "Grade 11 Paper 2 (Q5 - Na₂CO₃ + HCl & Molecular Formula of NO₂)",
                "image_url": "/static/papers/chem_stoich_p2_na2co3_hcl.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        1,
                        "[Q5.1] Write down the FORMULA of the substance that causes the brisk effervescence that is seen.",
                        "text",
                        "co2",
                        [
                            "Effervescence (fizzing/bubbling) is caused by a gas escaping from the solution.",
                            "Look at the gaseous product in Na₂CO₃(s) + 2HCl(aq) → 2NaCl(aq) + CO₂(g) + H₂O(ℓ)."
                        ],
                        "STEP-BY-STEP MEMO [1 mark]:\n"
                        "• Answer: CO₂ (carbon dioxide gas) (✓)"
                    ),
                    (
                        4,
                        "[Q5.2.2] In the reaction of 10,6 g Na₂CO₃ with EXCESS HCl, which substance is the limiting reagent? (Enter Na2CO3 or HCl).",
                        "text",
                        "na2co3",
                        [
                            "First check Q5.2.1 (Definition of one mole, 2 marks) in the memo.",
                            "Because HCl is in EXCESS, the other reactant (Na₂CO₃) is completely used up first."
                        ],
                        "STEP-BY-STEP MEMO [Q5.2.1 + Q5.2.2]:\n"
                        "• [Q5.2.1 Definition of One Mole - 2 marks]: One mole is the amount of substance having the same number of particles as there are atoms in 12 g of carbon-12. (✓✓)\n\n"
                        "• [Q5.2.2 Limiting Reagent - 2 marks]:\n"
                        "  - Limiting reagent: Na₂CO₃ (sodium carbonate) (✓)\n"
                        "  - Reason: HCl is in excess, so Na₂CO₃ is completely consumed first and stops the reaction. (✓)"
                    ),
                    (
                        5,
                        "[Q5.2.3] Calculate the mass of CO₂ (in g) produced when 10,6 g of Na₂CO₃ reacts completely (M(Na₂CO₃) = 106 g·mol⁻¹, M(CO₂) = 44 g·mol⁻¹).",
                        "numeric",
                        "4.4",
                        [
                            "Find moles of Na₂CO₃: n = m / M = 10,6 / 106 = 0,1 mol.",
                            "Mole ratio Na₂CO₃ : CO₂ = 1 : 1 → n(CO₂) = 0,1 mol → m(CO₂) = 0,1 × 44."
                        ],
                        "STEP-BY-STEP MEMO [5 marks]:\n"
                        "1. Moles of Na₂CO₃:\n"
                        "   • M(Na₂CO₃) = 2(23) + 12 + 3(16) = 106 g·mol⁻¹ (✓)\n"
                        "   • n(Na₂CO₃) = m / M = 10,6 / 106 = 0,1 mol (✓)\n\n"
                        "2. Moles and mass of CO₂ (ratio 1 : 1):\n"
                        "   • n(CO₂) = 0,1 mol (✓)\n"
                        "   • m(CO₂) = n · M = (0,1)(44) (✓)\n"
                        "   • m(CO₂) = 4,4 g (✓)"
                    ),
                    (
                        5,
                        "[Q5.2.4] Calculate the mass of sodium chloride (NaCl, in g) produced if 4,87 dm³ of CO₂ is produced at STP (Vm = 22,4 dm³·mol⁻¹, M(NaCl) = 58,5 g·mol⁻¹; round to 2 decimal places).",
                        "numeric",
                        "25.44",
                        [
                            "At STP, n(CO₂) = V / Vm = 4,87 / 22,4 = 0,2174 mol.",
                            "From balanced equation, ratio CO₂ : NaCl = 1 : 2 → n(NaCl) = 2 × 0,2174 = 0,4348 mol → m(NaCl) = 0,4348 × 58,5."
                        ],
                        "STEP-BY-STEP MEMO [5 marks]:\n"
                        "1. Moles of CO₂ at STP:\n"
                        "   • n(CO₂) = V / Vm = 4,87 / 22,4 = 0,2174 mol (0,22 mol) (✓✓)\n\n"
                        "2. Moles of NaCl (ratio CO₂ : NaCl = 1 : 2):\n"
                        "   • n(NaCl) = 2 × 0,2174 = 0,4348 mol (✓)\n\n"
                        "3. Mass of NaCl (M = 23 + 35,5 = 58,5 g·mol⁻¹):\n"
                        "   • m(NaCl) = n · M = (0,4348)(58,5) (✓)\n"
                        "   • m(NaCl) = 25,44 g (or 25,74 g if rounded to 0,22 mol) (✓)"
                    ),
                    (
                        5,
                        "[Q5.3.2] The empirical formula of a gas is NO₂. Exactly 46 g of this gas occupies 11,2 dm³ at STP. Find the molecular formula of this compound.",
                        "text",
                        "n2o4",
                        [
                            "First check Q5.3.1 (Avogadro's Law: equal volumes of all gases at the same temperature and pressure contain equal numbers of molecules, 2 marks) in the memo.",
                            "At STP, n = V / Vm = 11,2 / 22,4 = 0,5 mol → Molar mass M = m / n = 46 / 0,5 = 92 g·mol⁻¹. Divide 92 by M(NO₂) = 46 to get n = 2!"
                        ],
                        "STEP-BY-STEP MEMO [Q5.3.1 + Q5.3.2]:\n"
                        "• [Q5.3.1 Avogadro's Law - 2 marks]: Equal volumes of all gases at the same temperature and pressure contain the same number of molecules (or moles). (✓✓)\n\n"
                        "• [Q5.3.2 Molecular Formula - 3 marks]:\n"
                        "  1. Calculate moles and true molar mass (M):\n"
                        "     • n = V / Vm = 11,2 / 22,4 = 0,5 mol (✓)\n"
                        "     • M = m / n = 46 / 0,5 = 92 g·mol⁻¹ (✓)\n"
                        "  2. Find multiplier:\n"
                        "     • M(NO₂) = 14 + 2(16) = 46 g·mol⁻¹\n"
                        "     • Ratio = 92 / 46 = 2 → Molecular formula = 2 × (NO₂) = N₂O₄ (✓)"
                    )
                ]
            },
            {
                "paper_id": "chem_stoich_p3",
                "title": "Grade 11 Paper 2 (Q5 - Aspirin Empirical Formula & Hydrated Na₂CO₃)",
                "image_url": "/static/papers/chem_stoich_p3_aspirin_hydrate.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        8,
                        "[Q5.1.2] Aspirin consists of 60,0% carbon, 4,44% hydrogen, and the rest oxygen. Determine the empirical formula of aspirin.",
                        "text",
                        "c9h8o4",
                        [
                            "First find % O = 100 - (60,0 + 4,44) = 35,56%. Divide each mass by molar mass: C = 60,0/12 = 5,00; H = 4,44/1 = 4,44; O = 35,56/16 = 2,2225.",
                            "Divide all three by the smallest (2,2225): C = 2,25; H = 2,00; O = 1,00 → multiply by 4 to get whole numbers!"
                        ],
                        "STEP-BY-STEP MEMO [Q5.1.1 (2 marks) + Q5.1.2 (6 marks)]:\n"
                        "• [Q5.1.1 Definition of Empirical Formula - 2 marks]: The simplest whole-number ratio of atoms of each element in a compound. (✓✓)\n\n"
                        "• [Q5.1.2 Empirical Formula of Aspirin - 6 marks]:\n"
                        "  1. Percentage of Oxygen:\n"
                        "     % O = 100 - (60,0 + 4,44) = 35,56% (✓)\n"
                        "  2. Moles in 100 g sample:\n"
                        "     • n(C) = 60,0 / 12 = 5,00 mol (✓)\n"
                        "     • n(H) = 4,44 / 1 = 4,44 mol (✓)\n"
                        "     • n(O) = 35,56 / 16 = 2,2225 mol (✓)\n"
                        "  3. Divide by smallest (2,2225):\n"
                        "     • C : H : O = 2,25 : 2,00 : 1,00 (✓)\n"
                        "     • Multiply by 4 for whole numbers → 9 : 8 : 4 → Empirical formula: C₉H₈O₄ (✓)"
                    ),
                    (
                        2,
                        "[Q5.1.3] If the molecular mass of aspirin is 180 g·mol⁻¹, what is its molecular formula?",
                        "text",
                        "c9h8o4",
                        [
                            "Calculate the formula mass of C₉H₈O₄: 9(12) + 8(1) + 4(16) = 108 + 8 + 64.",
                            "Compare M(C₉H₈O₄) = 180 g·mol⁻¹ to the given molecular mass 180 g·mol⁻¹."
                        ],
                        "STEP-BY-STEP MEMO [2 marks]:\n"
                        "• M(C₉H₈O₄) = 9(12) + 8(1) + 4(16) = 180 g·mol⁻¹ (✓)\n"
                        "• Multiplier = 180 / 180 = 1 → Molecular formula: C₉H₈O₄ (✓)"
                    ),
                    (
                        4,
                        "[Q5.2] The molar mass of hydrated sodium carbonate (Na₂CO₃·xH₂O) is 268 g·mol⁻¹. Calculate the number of moles of water (x) in the compound.",
                        "numeric",
                        "9",
                        [
                            "Calculate M(Na₂CO₃) = 2(23) + 12 + 3(16) = 106 g·mol⁻¹, and M(H₂O) = 18 g·mol⁻¹.",
                            "Set up: 106 + 18x = 268 → 18x = 162 → x = 162 / 18."
                        ],
                        "STEP-BY-STEP MEMO [4 marks]:\n"
                        "• M(Na₂CO₃) = 2(23) + 12 + 3(16) = 106 g·mol⁻¹ (✓)\n"
                        "• M(Na₂CO₃·xH₂O) = 106 + 18x = 268 (✓)\n"
                        "• 18x = 268 - 106 = 162 (✓)\n"
                        "• x = 162 / 18 = 9 (formula: Na₂CO₃·9H₂O) (✓)"
                    )
                ]
            },

            {
                "paper_id": "chem_stoich_p4",
                "title": "Grade 11 Exemplar Paper 2 (Q6 - KCl + AgNO₃ Precipitate & CaCO₃ Purity)",
                "image_url": "/static/papers/chem_stoich_p4_kcl_agno3_caco3.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        7,
                        "[Q6.1.2] 55 cm³ of 0,25 mol·dm⁻³ KCl is mixed with 70 cm³ of 0,15 mol·dm⁻³ AgNO₃. Which substance is the limiting reagent? (Enter KCl or AgNO3).",
                        "text",
                        "agno3",
                        [
                            "First check Q6.1.1 (Limiting reagent definition, 2 marks) in the memo.",
                            "Calculate moles using n = c·V: n(KCl) = 0,25 × 0,055 = 0,01375 mol; n(AgNO₃) = 0,15 × 0,070 = 0,0105 mol. Ratio is 1 : 1, so the smaller mole amount runs out first!"
                        ],
                        "STEP-BY-STEP MEMO [Q6.1.1 (2 marks) + Q6.1.2 (5 marks)]:\n"
                        "• [Q6.1.1 Definition - 2 marks]: The limiting reagent is the reactant that is completely consumed in a chemical reaction (and limits the amount of product formed). (✓✓)\n\n"
                        "• [Q6.1.2 Limiting Reagent Calculation - 5 marks]:\n"
                        "  - n(KCl) = c·V = (0,25)(0,055) = 0,01375 mol (✓)\n"
                        "  - n(AgNO₃) = c·V = (0,15)(0,070) = 0,0105 mol (✓)\n"
                        "  - Mole ratio KCl : AgNO₃ = 1 : 1 → 0,0105 mol AgNO₃ requires 0,0105 mol KCl (KCl is in excess). (✓)\n"
                        "  - Limiting reagent: AgNO₃ (silver nitrate) (✓✓)"
                    ),
                    (
                        4,
                        "[Q6.1.3] Calculate the mass of AgCl (in g) that precipitated (M(AgCl) = 143,5 g·mol⁻¹; round to 2 decimal places).",
                        "numeric",
                        "1.51",
                        [
                            "Use the limiting reagent AgNO₃ (0,0105 mol): mole ratio AgNO₃ : AgCl = 1 : 1.",
                            "m(AgCl) = n × M = 0,0105 × 143,5."
                        ],
                        "STEP-BY-STEP MEMO [4 marks]:\n"
                        "• Mole ratio AgNO₃ : AgCl = 1 : 1 → n(AgCl) = 0,0105 mol (✓)\n"
                        "• m(AgCl) = n · M = (0,0105)(143,5) (✓✓)\n"
                        "• m(AgCl) = 1,51 g (1,507 g) (✓)"
                    ),
                    (
                        3,
                        "[Q6.2.1] Mary heats 50 g of impure CaCO₃ (CaCO₃ → CaO + CO₂). Determine the number of moles in 50 g of CaCO₃ (M(CaCO₃) = 100 g·mol⁻¹).",
                        "numeric",
                        "0.5",
                        [
                            "Use n = m / M with m = 50 g and M(CaCO₃) = 40 + 12 + 3(16) = 100 g·mol⁻¹.",
                            "n = 50 / 100."
                        ],
                        "STEP-BY-STEP MEMO [3 marks]:\n"
                        "• n = m / M (✓)\n"
                        "• n = 50 / 100 (✓)\n"
                        "• n = 0,5 mol (✓)"
                    ),
                    (
                        5,
                        "[Q6.2.2] She obtains only 18,2 g of CO₂ gas. Determine the percentage purity (in %) of the CaCO₃ (M(CO₂) = 44 g·mol⁻¹; round to 2 decimal places).",
                        "numeric",
                        "82.73",
                        [
                            "Find moles of CO₂ collected: n(CO₂) = 18,2 / 44 = 0,4136 mol → n(pure CaCO₃) = 0,4136 mol.",
                            "m(pure CaCO₃) = 0,4136 × 100 = 41,36 g → % purity = (41,36 / 50) × 100."
                        ],
                        "STEP-BY-STEP MEMO [5 marks]:\n"
                        "1. Moles of CO₂ produced:\n"
                        "   • n(CO₂) = m / M = 18,2 / 44 = 0,4136 mol (0,41 mol) (✓)\n\n"
                        "2. Mass of pure CaCO₃ reacted (ratio 1 : 1):\n"
                        "   • n(CaCO₃)_pure = 0,4136 mol (✓)\n"
                        "   • m(CaCO₃)_pure = (0,4136)(100) = 41,36 g (✓)\n\n"
                        "3. Percentage purity:\n"
                        "   • % purity = (41,36 / 50) × 100 (✓)\n"
                        "   • % purity = 82,73% (or 82,00% if rounded to 0,41 mol) (✓)"
                    ),
                    (
                        5,
                        "[Q6.2.3] Calculate the mass of CO₂ gas (in g) that Mary could collect if the 50 g CaCO₃ was only 70% pure.",
                        "numeric",
                        "15.4",
                        [
                            "70% of 50 g = 35 g of pure CaCO₃ → n(CaCO₃) = 35 / 100 = 0,35 mol.",
                            "n(CO₂) = 0,35 mol → m(CO₂) = 0,35 × 44."
                        ],
                        "STEP-BY-STEP MEMO [5 marks]:\n"
                        "• m(pure CaCO₃) = 70% × 50 g = 35 g (✓)\n"
                        "• n(CaCO₃) = 35 / 100 = 0,35 mol (✓)\n"
                        "• Ratio CaCO₃ : CO₂ = 1 : 1 → n(CO₂) = 0,35 mol (✓)\n"
                        "• m(CO₂) = n · M = (0,35)(44) (✓)\n"
                        "• m(CO₂) = 15,4 g (✓)"
                    )
                ]
            }

        ],

        "12. Energy and Chemical Change": [
        {
            "paper_id": "chem_energy_p1",
            "title": "Grade 11 Exemplar Paper 2 (Q6 - Chemical Cold Pack Potential Energy)",
            "image_url": "/static/papers/chem_energy_p1_cold_pack.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.1] Is the activation of the chemical cold pack an EXOTHERMIC or ENDOTHERMIC reaction?",
                    "text",
                    "endothermic",
                    [
                        "Look at the potential energy diagram: the energy of the products (right) is HIGHER than the energy of the reactants (left).",
                        "Also check Q6.2 (Reason: ΔH > 0 / energy of products is greater than energy of reactants) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q6.1 + Q6.2]:\n"
                    "• [Q6.1 Type of Reaction - 1 mark]: Endothermic (✓)\n"
                    "• [Q6.2 Reason - 1 mark]: The potential energy of the products is higher than the potential energy of the reactants (ΔH > 0 / heat energy is absorbed from the surroundings). (✓)"
                ),
                (
                    1,
                    "[Q6.3] Which letter on the diagram (A, B, C, D, E or F) represents the activation energy of the forward reaction?",
                    "text",
                    "c",
                    [
                        "Activation energy of the forward reaction is the energy difference from the REACTANTS level up to the peak (activated complex).",
                        "Look at arrow C."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: C (energy from reactants to the activated complex) (✓)"
                ),
                (
                    4,
                    "[Q6.4] Explain how a catalyst would affect the activation energy in the reaction (does it INCREASE, DECREASE or REMAIN THE SAME?).",
                    "text",
                    "decrease",
                    [
                        "A catalyst provides an alternative reaction pathway with a lower energy barrier.",
                        "Also check Q6.5 (2 marks: how the cold pack reduces ankle swelling via kinetic molecular theory) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q6.4 + Q6.5]:\n"
                    "• [Q6.4 Effect of Catalyst - 2 marks]:\n"
                    "  - A catalyst DECREASES the activation energy (✓) by providing an alternative reaction pathway of lower activation energy (without changing ΔH). (✓)\n\n"
                    "• [Q6.5 Cold Pack & Kinetic Molecular Theory - 2 marks]:\n"
                    "  - Because the reaction in the cold pack is endothermic, it absorbs heat energy from the warm skin/ankle, lowering the temperature of the injured tissue. (✓)\n"
                    "  - The average kinetic energy of the blood/tissue particles decreases (they move slower), causing blood vessels to constrict (vasoconstriction) and reducing blood flow and swelling. (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_energy_p2",
            "title": "Grade 11 Paper 2 (Q6 - Endothermic Potential Energy Profile A–F)",
            "image_url": "/static/papers/chem_energy_p2_endothermic_profile.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q6.1] What will happen to the temperature of the surroundings of the above endothermic reaction? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                    "text",
                    "decreases",
                    [
                        "An endothermic reaction absorbs heat energy FROM the surroundings.",
                        "When the surroundings lose thermal energy, their temperature drops."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: DECREASES (✓)\n"
                    "• Explanation: An endothermic reaction absorbs heat energy from the surroundings, causing the temperature of the surroundings to drop. (✓)"
                ),
                (
                    1,
                    "[Q6.2] Which lettered interval on the diagram (A, B, C, D, E or F) represents the activation energy of the REVERSE reaction?",
                    "text",
                    "e",
                    [
                        "For the reverse reaction (Products → Reactants), activation energy is the distance from the PRODUCTS level up to the peak (activated complex).",
                        "Look at arrow E (or C - B / C - F)."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: E (or C - B / C - F) (✓)"
                ),
                (
                    6,
                    "[Q6.4] Using ONLY the letters from the graph (A, B, C, D, E, F), write a mathematical formula to calculate the change in enthalpy (ΔH) of this reaction (e.g. D - A).",
                    "text",
                    "d - a",
                    [
                        "ΔH = H(products) - H(reactants). On the graph, D is the potential energy of products and A is the potential energy of reactants (arrow B or F also equals D - A).",
                        "Also check Q6.3.1 & Q6.3.2 (catalyst lowers peak C and E without changing A, D, or ΔH) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q6.3.1 + Q6.3.2 + Q6.4]:\n"
                    "• [Q6.3.1 Catalyst Effect on Potential Energy - 2 marks]:\n"
                    "  - A catalyst lowers the potential energy of the activated complex (peak of the curve), thereby decreasing the activation energy (C and E). (✓)\n"
                    "  - It has NO effect on the potential energy of the reactants (A), products (D), or ΔH (B / F). (✓)\n\n"
                    "• [Q6.3.2 Dashed Curve Sketch - 2 marks]:\n"
                    "  - Dashed curve starts at the exact same reactant energy level (A) and ends at the exact same product energy level (D) (✓), with a lower peak/activated complex (✓).\n\n"
                    "• [Q6.4 Enthalpy Change Formula - 2 marks]:\n"
                    "  - ΔH = D - A (or ΔH = C - E, or ΔH = B, or ΔH = F) (✓✓)"
                )
            ]
        },
            {
                "paper_id": "chem_energy_p3",
                "title": "Grade 11 Exemplar Paper 2 (Q8 - NH₄Cl + H₂O Potential Energy Profile)",
                "image_url": "/static/papers/chem_energy_p3_nh4cl_profile.png",
                "youtube_url": "https://youtube.com",
                "questions": [
                    (
                        3,
                        "[Q8.1] Is NH₄Cl + H₂O → NH₄⁺ + Cl⁻ + H₂O an EXOTHERMIC or ENDOTHERMIC reaction?",
                        "text",
                        "endothermic",
                        [
                            "Look at the energy values on the y-axis: reactants start at 0 kJ·mol⁻¹ and products end higher at 14,8 kJ·mol⁻¹.",
                            "Also check Q8.2 (Explanation: energy of products is higher than energy of reactants / ΔH > 0, 2 marks) in the memo."
                        ],
                        "STEP-BY-STEP MEMO [Q8.1 + Q8.2]:\n"
                        "• [Q8.1 Type of Reaction - 1 mark]: Endothermic (✓)\n"
                        "• [Q8.2 Explanation - 2 marks]:\n"
                        "  - The potential energy of the products (14,8 kJ·mol⁻¹) is greater than the potential energy of the reactants (0 kJ·mol⁻¹), so ΔH > 0 (net heat energy is absorbed). (✓✓)"
                    ),
                    (
                        2,
                        "[Q8.3] State the enthalpy change (ΔH, in kJ·mol⁻¹) of this reaction.",
                        "numeric",
                        "14.8",
                        [
                            "ΔH = E(products) - E(reactants) = 14,8 - 0.",
                            "Positive because it is endothermic (+14,8 kJ·mol⁻¹)."
                        ],
                        "STEP-BY-STEP MEMO [2 marks]:\n"
                        "• ΔH = H(products) - H(reactants) = 14,8 - 0 = +14,8 kJ·mol⁻¹ (interval 1 or 6) (✓✓)"
                    ),
                    (
                        1,
                        "[Q8.4] Which number on the graph (1, 2, 3, 4, 5 or 6) represents the enthalpy for the REVERSE reaction?",
                        "numeric",
                        "6",
                        [
                            "The enthalpy difference between products (14,8) and reactants (0) is shown by interval 1 (upwards) and interval 6 (downwards, reverse).",
                            "Enter 6 (or 1)."
                        ],
                        "STEP-BY-STEP MEMO [1 mark]:\n"
                        "• Answer: 6 (or 1 — represents ΔH_reverse = -14,8 kJ·mol⁻¹) (✓)"
                    ),
                    (
                        3,
                        "[Q8.6] Give the number on the graph (1, 2, 3, 4, 5 or 6) that represents the activated complex.",
                        "numeric",
                        "3",
                        [
                            "First check Q8.5 (Activation energy definition: minimum energy needed for a reaction to take place, 2 marks) in the memo.",
                            "The activated complex is the unstable transition state at the very peak (20 kJ·mol⁻¹), labelled 3."
                        ],
                        "STEP-BY-STEP MEMO [Q8.5 (2 marks) + Q8.6 (1 mark)]:\n"
                        "• [Q8.5 Definition of Activation Energy - 2 marks]: Activation energy is the minimum energy needed for a reaction to take place. (✓✓)\n"
                        "• [Q8.6 Activated Complex Label - 1 mark]: 3 (at 20 kJ·mol⁻¹) (✓)"
                    ),
                    (
                        4,
                        "[Q8.7] How would a catalyst affect the activation energy in this reaction? Write only INCREASES, DECREASES or REMAINS THE SAME.",
                        "text",
                        "decreases",
                        [
                            "A catalyst provides an alternative pathway of lower activation energy.",
                            "Also check Q8.8 (Dotted curve starts at 0 and ends at 14,8 with a lower peak below 20 kJ·mol⁻¹, 2 marks) in the memo."
                        ],
                        "STEP-BY-STEP MEMO [Q8.7 (2 marks) + Q8.8 (2 marks)]:\n"
                        "• [Q8.7 Effect of Catalyst - 2 marks]:\n"
                        "  - A catalyst DECREASES the activation energy (✓) by providing an alternative reaction pathway of lower activation energy. (✓)\n\n"
                        "• [Q8.8 Dotted Line Sketch - 2 marks]:\n"
                        "  - Dotted curve starts at 0 kJ·mol⁻¹ and ends at 14,8 kJ·mol⁻¹ (ΔH unchanged) (✓), with a lower peak below 20 kJ·mol⁻¹ (✓)."
                    )
                ]
            }

        ],

    "13. Acids, Bases & Redox Reactions": [
        {
            "paper_id": "chem_acid_p1",
            "title": "Grade 11 Exemplar Paper 2 (Q7 - Haber Process Redox Reactions)",
            "image_url": "/static/papers/chem_acid_p1_haber_redox.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q7.1] Define the term 'oxidation' in terms of electron transfer.",
                    "text",
                    "loss of electrons",
                    [
                        "Remember OIL RIG: Oxidation Is Loss...",
                        "Oxidation is the loss of electrons."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Oxidation is the loss of electrons. (✓✓)"
                ),
                (
                    4,
                    "[Q7.3] In the Haber process (N₂ + 3H₂ → 2NH₃), identify the oxidising agent (enter formula or name).",
                    "text",
                    "n2",
                    [
                        "First check Q7.2 Reduction half-reaction (2 marks): N₂ + 6H⁺ + 6e⁻ → 2NH₃ (or N₂ + 6e⁻ → 2N³⁻).",
                        "The oxidising agent is the substance that gets REDUCED (gains electrons) — N₂ goes from oxidation state 0 to -3."
                    ],
                    "STEP-BY-STEP MEMO [Q7.2 + Q7.3]:\n"
                    "• [Q7.2 Reduction Half-Reaction - 2 marks]:\n"
                    "  N₂ + 6H⁺ + 6e⁻ → 2NH₃ (or N₂ + 6e⁻ → 2N³⁻) (✓✓)\n\n"
                    "• [Q7.3 Oxidising Agent - 2 marks]:\n"
                    "  N₂ / Nitrogen (nitrogen is reduced because its oxidation number decreases from 0 in N₂ to -3 in NH₃). (✓✓)"
                ),
                (
                    2,
                    "[Q7.4] Calculate the oxidation number of nitrogen in HNO₃ (enter a signed or whole number like +5 or 5).",
                    "numeric",
                    "5",
                    [
                        "In a neutral compound, the sum of oxidation numbers equals 0: (+1 for H) + x + 3(-2 for O) = 0.",
                        "1 + x - 6 = 0 → x = +5."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Sum of oxidation numbers in HNO₃ = 0:\n"
                    "  (+1) + x + 3(-2) = 0 (✓)\n"
                    "  1 + x - 6 = 0 → x = +5 (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_acid_p2",
            "title": "Grade 11 Paper 2 (Q7 - Sulphuric Acid Ionisation & Titration)",
            "image_url": "/static/papers/chem_acid_p2_h2so4_titration.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q7.1.1] Give the Lowry-Brønsted definition of an acid.",
                    "text",
                    "proton donor",
                    [
                        "Lowry-Brønsted defines acids and bases in terms of H⁺ ions (protons).",
                        "An acid is a proton (H⁺ ion) donor."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: An acid is a proton (H⁺ ion) donor. (✓✓)"
                ),
                (
                    2,
                    "[Q7.1.2] Write down the FORMULA of the conjugate acid of HSO₄⁻ (first) and the conjugate base of HSO₄⁻ (second).",
                    "text",
                    "h2so4",
                    [
                        "To form the conjugate ACID of HSO₄⁻, ADD one H⁺: HSO₄⁻ + H⁺ → H₂SO₄.",
                        "To form the conjugate BASE of HSO₄⁻, REMOVE one H⁺: HSO₄⁻ - H⁺ → SO₄²⁻."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Conjugate acid of HSO₄⁻: H₂SO₄ (✓)\n"
                    "• Conjugate base of HSO₄⁻: SO₄²⁻ (✓)"
                ),
                (
                    2,
                    "[Q7.1.3] Which ONE of the compounds/ions in reactions (I) and (II) is an ampholyte?",
                    "text",
                    "hso4-",
                    [
                        "An ampholyte acts as a base in reaction (I) (accepting H⁺ to form H₂SO₄) and as an acid in reaction (II) (donating H⁺ to form SO₄²⁻).",
                        "Also note H₂O is an ampholyte in general, though HSO₄⁻ is shown acting as both across (I) and (II)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Answer: HSO₄⁻ (hydrogen sulphate ion) (also accept H₂O / water) (✓✓)"
                ),
                (
                    2,
                    "[Q7.2.1] Why is H₂SO₄ regarded as a strong acid?",
                    "text",
                    "ionises completely",
                    [
                        "Strong acids donate protons completely when dissolved in water.",
                        "Include the keywords 'ionises completely in water to form a high concentration of H₃O⁺ ions'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Reason: H₂SO₄ ionises completely in water to form a high concentration of hydronium (H₃O⁺) ions. (✓✓)"
                ),
                (
                    3,
                    "[Q7.2.2] How many moles of NaHCO₃ are present in 20 cm³ of the 0,2 mol·dm⁻³ NaHCO₃ solution?",
                    "numeric",
                    "0.004",
                    [
                        "Convert volume to dm³: V = 20 cm³ / 1 000 = 0,02 dm³.",
                        "Use n = c·V = 0,2 × 0,02."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• V = 20 / 1 000 = 0,02 dm³ (✓)\n"
                    "• n = c · V = (0,2)(0,02) (✓)\n"
                    "• n = 0,004 mol (or 4 × 10⁻³ mol) (✓)"
                ),
                (
                    2,
                    "[Q7.2.3] Determine the number of moles of H₂SO₄ that are neutralised by 20 cm³ of the 0,2 mol·dm⁻³ NaHCO₃ solution.",
                    "numeric",
                    "0.002",
                    [
                        "Look at the balanced equation: 2NaHCO₃ + H₂SO₄ → Na₂SO₄ + 2CO₂ + 2H₂O.",
                        "Mole ratio NaHCO₃ : H₂SO₄ = 2 : 1 → n(H₂SO₄) = 0,004 / 2."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Mole ratio NaHCO₃ : H₂SO₄ = 2 : 1 (✓)\n"
                    "• n(H₂SO₄) = 0,004 / 2 = 0,002 mol (or 2 × 10⁻³ mol) (✓)"
                ),
                (
                    3,
                    "[Q7.2.4] Calculate the concentration (in mol·dm⁻³) of the 12 cm³ H₂SO₄ solution (round to 2 decimal places).",
                    "numeric",
                    "0.17",
                    [
                        "Convert 12 cm³ to dm³: V = 12 / 1 000 = 0,012 dm³.",
                        "Use c = n / V = 0,002 / 0,012."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• c = n / V (✓)\n"
                    "• c = 0,002 / 0,012 (✓)\n"
                    "• c = 0,17 mol·dm⁻³ (0,167 mol·dm⁻³) (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_acid_p3",
            "title": "Grade 11 Exemplar Paper 2 (Q7 - Diprotic Acid, Ampholyte & Indicator)",
            "image_url": "/static/papers/chem_acid_p3_diprotic_indicator.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    4,
                    "[Q7.1.2] Give a reason why sulphuric acid (H₂SO₄) is referred to as a diprotic acid.",
                    "text",
                    "two protons",
                    [
                        "First check Q7.1.1 (Lowry-Brønsted acid = proton donor, 2 marks) in the memo.",
                        "'Di-' means two and '-protic' refers to H⁺ ions (protons) donated per molecule."
                    ],
                    "STEP-BY-STEP MEMO [Q7.1.1 + Q7.1.2]:\n"
                    "• [Q7.1.1 Definition of Acid - 2 marks]: An acid is a proton (H⁺ ion) donor. (✓✓)\n\n"
                    "• [Q7.1.2 Reason for Diprotic Acid - 2 marks]:\n"
                    "  One molecule of H₂SO₄ can donate TWO protons (H⁺ ions) when it ionises in water. (✓✓)"
                ),
                (
                    1,
                    "[Q7.1.3] Write down ONE word for 'can behave either as an acid or a base' (describing HSO₄⁻).",
                    "text",
                    "ampholyte",
                    [
                        "Starts with 'amphi-' or 'ampho-'.",
                        "Accepted: ampholyte or amphiprotic."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: Ampholyte (or amphiprotic) (✓)"
                ),
                (
                    5,
                    "[Q7.2.1] What is meant by a 'standard solution'?",
                    "text",
                    "concentration is known",
                    [
                        "In a titration, one solution has an accurately known concentration so it can be used to find an unknown concentration.",
                        "Also check Q7.2.2 (Balanced equation: H₂SO₄(aq) + 2H₂O(ℓ) → 2H₃O⁺(aq) + SO₄²⁻(aq), 3 marks) in the memo."
                    ],
                    "STEP-BY-STEP MEMO [Q7.2.1 + Q7.2.2]:\n"
                    "• [Q7.2.1 Standard Solution - 2 marks]: A solution of which the exact concentration is known. (✓✓)\n\n"
                    "• [Q7.2.2 Balanced Equation with Water - 3 marks]:\n"
                    "  H₂SO₄(aq) + 2H₂O(ℓ) → 2H₃O⁺(aq) + SO₄²⁻(aq) (✓✓✓)\n"
                    "  (Also accept step 1: H₂SO₄(aq) + H₂O(ℓ) → H₃O⁺(aq) + HSO₄⁻(aq))"
                ),
                (
                    5,
                    "[Q7.3.1] 20 cm³ of 0,2 mol·dm⁻³ NaHCO₃ neutralises 12 cm³ of H₂SO₄ (2NaHCO₃ + H₂SO₄ → Na₂SO₄ + 2CO₂ + 2H₂O). Calculate the concentration (in mol·dm⁻³) of the H₂SO₄ solution (round to 2 decimal places).",
                    "numeric",
                    "0.17",
                    [
                        "Use ca·Va / cb·Vb = na / nb → (ca × 12) / (0,2 × 20) = 1 / 2.",
                        "ca = (0,2 × 20) / (2 × 12) = 4 / 24 = 0,167 mol·dm⁻³."
                    ],
                    "STEP-BY-STEP MEMO [5 marks]:\n"
                    "• (ca · Va) / (cb · Vb) = na / nb (✓)\n"
                    "• (ca × 12) / (0,2 × 20) = 1 / 2 (✓✓)\n"
                    "• ca = (0,2 × 20) / (2 × 12) = 4 / 24 (✓)\n"
                    "• ca = 0,17 mol·dm⁻³ (0,167 mol·dm⁻³) (✓)"
                ),
                (
                    3,
                    "[Q7.3.2] Which ONE of the indicators in the table (Methyl orange, Bromothymol blue, or Phenolphthalein) should be used in this titration?",
                    "text",
                    "methyl orange",
                    [
                        "Look at the reactants: H₂SO₄ is a STRONG ACID and NaHCO₃ is a WEAK BASE.",
                        "A strong acid + weak base titration has an ACIDIC equivalence point (pH < 7, around 3–4,5), matching Methyl orange (3,1–4,4)!"
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• Indicator: Methyl orange (✓)\n"
                    "• Explanation:\n"
                    "  - This is a titration between a STRONG ACID (H₂SO₄) and a WEAK BASE (NaHCO₃). (✓)\n"
                    "  - The equivalence point occurs in an acidic medium (pH < 7), which falls inside the pH colour-change range of methyl orange (3,1 – 4,4). (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_acid_p4",
            "title": "Grade 11 Exemplar Paper 2 (Q8 - Acid-Carbonate & Conjugate Pairs)",
            "image_url": "/static/papers/chem_acid_p4_mgco3_conjugate.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q8.1] Define a Brønsted-Lowry acid.",
                    "text",
                    "proton donor",
                    [
                        "Brønsted-Lowry defines acids and bases in terms of H⁺ ions (protons).",
                        "An acid is a proton (H⁺ ion) donor."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: A Brønsted-Lowry acid is a proton (H⁺ ion) donor. (✓✓)"
                ),
                (
                    2,
                    "[Q8.2] Predict the products of H₂SO₄ + MgCO₃ → (enter the three chemical formulas separated by spaces, e.g. MgSO4 CO2 H2O).",
                    "text",
                    "mgso4",
                    [
                        "Acid + Metal Carbonate → Salt + Carbon Dioxide + Water.",
                        "Products: MgSO₄ + CO₂ + H₂O."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Balanced Equation: H₂SO₄ + MgCO₃ → MgSO₄ + CO₂ + H₂O (✓✓)"
                ),
                (
                    4,
                    "[Q8.3] In the reaction NaCN(aq) + HBr(aq) → NaBr(aq) + HCN(aq), identify the Brønsted-Lowry ACID (enter formula).",
                    "text",
                    "hbr",
                    [
                        "Look at which reactant donates a proton (H⁺): HBr donates H⁺ to become Br⁻ (in NaBr).",
                        "Review both conjugate acid-base pairs in the memo after submitting."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Pair 1: HBr (Brønsted-Lowry ACID — proton donor) and Br⁻ / NaBr (conjugate BASE) (✓✓)\n"
                    "• Pair 2: CN⁻ / NaCN (Brønsted-Lowry BASE — proton acceptor) and HCN (conjugate ACID) (✓✓)"
                )
            ]
        },
        {
            "paper_id": "chem_acid_p5",
            "title": "Grade 11 Exemplar Paper 2 (Q8 - Zinc Sulphate & Aluminium Redox)",
            "image_url": "/static/papers/chem_acid_p5_znso4_al_redox.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q8.1] Define a redox reaction.",
                    "text",
                    "transfer of electrons",
                    [
                        "A redox reaction involves both oxidation and reduction occurring simultaneously.",
                        "Include 'a reaction involving the transfer of electrons' (or a change in oxidation numbers)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: A redox reaction is a reaction in which electrons are transferred from one substance to another (oxidation and reduction occur simultaneously). (✓✓)"
                ),
                (
                    6,
                    "[Q8.2.1 – Q8.2.3] For ZnSO₄ + Al → Al₂(SO₄)₃ + Zn, what is the coefficient of Zn²⁺ (or ZnSO₄) in the balanced net redox equation?",
                    "numeric",
                    "3",
                    [
                        "Oxidation half-reaction: Al → Al³⁺ + 3e⁻ (multiply by 2). Reduction half-reaction: Zn²⁺ + 2e⁻ → Zn (multiply by 3) to balance 6 electrons!",
                        "Balanced net ionic equation: 2Al + 3Zn²⁺ → 2Al³⁺ + 3Zn."
                    ],
                    "STEP-BY-STEP MEMO [Q8.2.1 (2 marks) + Q8.2.2 (2 marks) + Q8.2.3 (2 marks)]:\n"
                    "• [Q8.2.1 Oxidation Half-Reaction - 2 marks]: Al → Al³⁺ + 3e⁻ (✓✓)\n"
                    "• [Q8.2.2 Reduction Half-Reaction - 2 marks]: Zn²⁺ + 2e⁻ → Zn (✓✓)\n"
                    "• [Q8.2.3 Balanced Net Reaction - 2 marks]:\n"
                    "  2Al + 3Zn²⁺ → 2Al³⁺ + 3Zn (or 2Al + 3ZnSO₄ → Al₂(SO₄)₃ + 3Zn) (✓✓)"
                ),
                (
                    1,
                    "[Q8.3] Identify the reducing agent in this reaction (enter symbol or name).",
                    "text",
                    "al",
                    [
                        "The reducing agent is the substance that gets OXIDISED (loses electrons).",
                        "Al loses 3 electrons to become Al³⁺."
                    ],
                    "STEP-BY-STEP MEMO [1 mark]:\n"
                    "• Answer: Al / Aluminium (Al is oxidised from 0 to +3 and donates electrons to Zn²⁺). (✓)"
                )
            ]
        },
        {
            "paper_id": "chem_acid_p6",
            "title": "Grade 11 Exemplar Paper 2 (Q9 - Dichromate & Fe²⁺ + Cl₂ Redox)",
            "image_url": "/static/papers/chem_acid_p6_fe_cl2_redox.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q9.1.1] Define 'oxidation' in terms of oxidation numbers.",
                    "text",
                    "increase in oxidation number",
                    [
                        "When an atom loses negatively charged electrons, its oxidation number goes UP.",
                        "Oxidation is an increase in oxidation number."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Oxidation is an increase in oxidation number. (✓✓)"
                ),
                (
                    2,
                    "[Q9.1.2] Calculate the oxidation number of chromium in Cr₂O₇²⁻ (enter a number like +6 or 6).",
                    "numeric",
                    "6",
                    [
                        "In a polyatomic ion, the sum of oxidation numbers equals the ion charge (-2): 2x + 7(-2) = -2.",
                        "2x - 14 = -2 → 2x = +12 → x = +6."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Sum of oxidation numbers in Cr₂O₇²⁻ = -2:\n"
                    "  2x + 7(-2) = -2 (✓)\n"
                    "  2x = +12 → x = +6 (✓)"
                ),
                (
                    3,
                    "[Q9.2.2] In Fe²⁺(aq) + Cl₂(g) → Fe³⁺(aq) + Cl⁻, identify the FORMULA of the reducing agent.",
                    "text",
                    "fe2+",
                    [
                        "First check Q9.2.1 (1 mark: it is a redox reaction because electrons are transferred / oxidation numbers of Fe and Cl change) in the memo.",
                        "Fe²⁺ increases in oxidation number from +2 to +3, so Fe²⁺ is oxidised and acts as the reducing agent!"
                    ],
                    "STEP-BY-STEP MEMO [Q9.2.1 (1 mark) + Q9.2.2 (2 marks)]:\n"
                    "• [Q9.2.1 Why Redox - 1 mark]: There is a transfer of electrons / the oxidation numbers of Fe (+2 to +3) and Cl (0 to -1) change. (✓)\n\n"
                    "• [Q9.2.2 Reducing Agent & Explanation - 2 marks]:\n"
                    "  - Formula: Fe²⁺ (✓)\n"
                    "  - Explanation: Fe²⁺ is oxidised because its oxidation number increases from +2 to +3. (✓)"
                ),
                (
                    6,
                    "[Q9.2.3 & Q9.2.4] Write down the coefficient of Fe²⁺ in the balanced net redox reaction for Fe²⁺(aq) + Cl₂(g) → Fe³⁺(aq) + Cl⁻.",
                    "numeric",
                    "2",
                    [
                        "Reduction half-reaction (Q9.2.3): Cl₂ + 2e⁻ → 2Cl⁻. Oxidation half-reaction: Fe²⁺ → Fe³⁺ + e⁻ (multiply by 2 to balance 2 electrons).",
                        "Balanced net equation (Q9.2.4): 2Fe²⁺(aq) + Cl₂(g) → 2Fe³⁺(aq) + 2Cl⁻(aq)."
                    ],
                    "STEP-BY-STEP MEMO [Q9.2.3 (2 marks) + Q9.2.4 (4 marks)]:\n"
                    "• [Q9.2.3 Reduction Half-Reaction - 2 marks]:\n"
                    "  Cl₂(g) + 2e⁻ → 2Cl⁻(aq) (✓✓)\n\n"
                    "• [Q9.2.4 Balanced Net Redox Equation - 4 marks]:\n"
                    "  2Fe²⁺(aq) + Cl₂(g) → 2Fe³⁺(aq) + 2Cl⁻(aq) (✓✓✓✓)"
                )
            ]
        }

    ],

    "14. The Lithosphere": [
        {
            "paper_id": "chem_litho_2023",
            "title": "DBE Nov 2023 Paper 2 (Q9 - The Lithosphere)",
            "image_url": "/static/papers/chem_litho_nov2023_q9.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (2,
                 "[DBE Nov 2023 P2 Q9.1] Name the process used to extract gold from low-grade gold ore using sodium cyanide.",
                 "text", "cyanidation",
                 ["Sodium cyanide dissolves the gold in the presence of oxygen and water.",
                  "Cyanidation (or cyanidation process)."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Answer: Cyanidation (cyanidation process). (✓✓)")
            ]
        },
        {
            "paper_id": "chem_litho_2022",
            "title": "DBE Nov 2022 Paper 2 (Q9 - The Lithosphere)",
            "image_url": "/static/papers/chem_litho_nov2022_q9.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (2, "[DBE Nov 2022 P2 Q9.1] Define the term 'ore'.", "text", "valuable minerals",
                 ["Not all rock is ore—only rock rich enough in minerals to mine profitably.",
                  "Rock that contains valuable minerals that can be mined profitably."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Definition: An ore is a volume of rock that contains valuable minerals in high enough concentrations to be mined profitably. (✓✓)")
            ]
        },
        {
            "paper_id": "chem_litho_2021",
            "title": "DBE Nov 2021 Paper 2 (Q9 - The Lithosphere)",
            "image_url": "/static/papers/chem_litho_nov2021_q9.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (2,
                 "[DBE Nov 2021 P2 Q9.1] Name the reducing agent added to recover solid gold from the gold-cyanide solution.",
                 "text", "zinc",
                 ["Fine metal dust is added to displace gold from solution.", "Zinc (Zn)."],
                 "STEP-BY-STEP MEMO [2 marks]:\n• Answer: Zinc (Zn). (✓✓)")
            ]
        }
    ]

}

PAST_PAPERS_G11 = {
    topic_name: [q for paper in papers for q in paper["questions"]]
    for topic_name, papers in EXAM_PAPERS_P1.items()
}
