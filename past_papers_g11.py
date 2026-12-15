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
            "title": "DBE Nov 2023 Paper 1 (Q7)",
            "image_url": "/static/papers/elec_nov2023_q7.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2023 P1 Q7.2] Two point charges, Q1 = +4 μC and Q2 = -6 μC, are 0,3 m apart in a vacuum. Calculate the magnitude of the electrostatic force between them in N (k = 9,0 × 10⁹).", "numeric", "2.4",
                 ["F = k·|Q1·Q2| / r².", "F = (9,0 × 10⁹ × 4 × 10⁻⁶ × 6 × 10⁻⁶) / (0,3)²."],
                 "F = 0,216 / 0,09 = 2,4 N")
            ]
        },
        {
            "paper_id": "elec_p2",
            "title": "DBE Nov 2022 Paper 1 (Q7)",
            "image_url": "/static/papers/elec_nov2022_q7.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2022 P1 Q7.2] Two identical spheres carrying charges of +8 nC and -2 nC touch each other and are then separated. Calculate the new charge on each sphere in nC.", "numeric", "3",
                 ["Q_new = (Q1 + Q2) / 2.", "(+8 + (-2)) / 2."],
                 "Q_new = (+8 - 2) / 2 = +3 nC")
            ]
        },
        {
            "paper_id": "elec_p3",
            "title": "DBE Nov 2021 Paper 1 (Q7)",
            "image_url": "/static/papers/elec_nov2021_q7.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q7.3] Calculate the magnitude of the electric field (in N/C) at a point 0,2 m away from a +8 nC (8 × 10⁻⁹ C) charge.", "numeric", "1800",
                 ["E = k·Q / r².", "E = (9,0 × 10⁹ × 8 × 10⁻⁹) / (0,2)²."],
                 "E = 72 / 0,04 = 1800 N·C⁻¹")
            ]
        }
    ],
    "10. Electromagnetism": [
        {
            "paper_id": "mag_p1",
            "title": "DBE Nov 2023 Paper 1 (Q8)",
            "image_url": "/static/papers/mag_nov2023_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2023 P1 Q8.2] A 100-turn solenoid experiences a magnetic flux change from 0,015 Wb to 0,005 Wb in 0,5 s. Calculate the magnitude of the induced emf in V.", "numeric", "2",
                 ["ΔΦ = 0,005 - 0,015 = -0,010 Wb.", "|ε| = 100 × (0,010 / 0,5)."],
                 "|ε| = 100 × 0,02 = 2 V")
            ]
        },
        {
            "paper_id": "mag_p2",
            "title": "DBE Nov 2022 Paper 1 (Q8)",
            "image_url": "/static/papers/mag_nov2022_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2022 P1 Q8.2] A circular coil of 50 turns experiences a change in magnetic flux of 0,04 Wb in 0,2 s. Calculate the magnitude of the induced emf in V.", "numeric", "10",
                 ["|ε| = N · (ΔΦ / Δt).", "|ε| = 50 × (0,04 / 0,2)."],
                 "|ε| = 50 × 0,2 = 10 V")
            ]
        },
        {
            "paper_id": "mag_p3",
            "title": "DBE Nov 2021 Paper 1 (Q8)",
            "image_url": "/static/papers/mag_nov2021_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q8.1] A flat rectangular loop of area 0,05 m² is placed perpendicular (θ = 0°) to a uniform magnetic field of 0,4 T. Calculate the magnetic flux through the loop in Wb.", "numeric", "0.02",
                 ["Φ = B·A·cos(0°).", "0,4 × 0,05 × 1."],
                 "Φ = 0,4 × 0,05 = 0,02 Wb")
            ]
        }
    ],
    "11. Electric Circuits": [
        {
            "paper_id": "circ_p1",
            "title": "DBE Nov 2023 Paper 1 (Q9)",
            "image_url": "/static/papers/circ_nov2023_q9.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2023 P1 Q9.1] A battery of emf 12 V and internal resistance 0,5 Ω is connected to an external resistor of 5,5 Ω. Calculate the current in the circuit in A.", "numeric", "2",
                 ["ε = I(R + r).", "12 = I(5,5 + 0,5)."],
                 "I = 12 / (5,5 + 0,5) = 12 / 6 = 2 A"),
                (3, "[DBE Nov 2023 P1 Q9.2] Calculate the terminal potential difference (V_external) across the 5,5 Ω resistor in V.", "numeric", "11",
                 ["V_ext = I × R.", "2 × 5,5."],
                 "V_ext = 2 × 5,5 = 11 V")
            ]
        },
        {
            "paper_id": "circ_p2",
            "title": "DBE Nov 2022 Paper 1 (Q9)",
            "image_url": "/static/papers/circ_nov2022_q9.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2022 P1 Q9.2] Two resistors of 6 Ω and 3 Ω are connected in parallel. Calculate their effective parallel resistance in Ω.", "numeric", "2",
                 ["1/Rp = 1/6 + 1/3 = 3/6.", "Rp = 6 / 3."],
                 "1/Rp = 1/6 + 2/6 = 3/6 -> Rp = 2 Ω")
            ]
        },
        {
            "paper_id": "circ_p3",
            "title": "DBE Nov 2021 Paper 1 (Q9)",
            "image_url": "/static/papers/circ_nov2021_q9.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q9.3] A 60 W light bulb operates at 220 V for 5 minutes (300 s). Calculate the electrical energy dissipated in Joules (J).", "numeric", "18000",
                 ["E = P × t (convert 5 minutes to 300 s).", "60 × 300."],
                 "E = 60 × (5 × 60) = 60 × 300 = 18 000 J")
            ]
        }
    ]
}

PAST_PAPERS_G11 = {
    topic_name: [q for paper in papers for q in paper["questions"]]
    for topic_name, papers in EXAM_PAPERS_P1.items()
}
