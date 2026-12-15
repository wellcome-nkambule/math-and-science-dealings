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
            "title": "DBE Nov 2023 Paper 1 (Q3)",
            "image_url": "/static/papers/newt_nov2023_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2023 P1 Q3.2] A 15 kg crate rests on a rough horizontal surface with μk = 0,25. Calculate the magnitude of the kinetic frictional force in N (g = 9,8 m/s²).", "numeric", "36.75",
                 ["N = m·g = 15 × 9,8 = 147 N.", "fk = μk × N = 0,25 × 147."],
                 "N = 15 × 9,8 = 147 N -> fk = 0,25 × 147 = 36,75 N")
            ]
        },
        {
            "paper_id": "newt_p2",
            "title": "DBE Nov 2022 Paper 1 (Q3)",
            "image_url": "/static/papers/newt_nov2022_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (5, "[DBE Nov 2022 P1 Q3.3] A 4 kg block and a 6 kg block connected by a light inextensible string are pulled on a frictionless surface by a 50 N horizontal force. Calculate the acceleration of the system in m/s².", "numeric", "5",
                 ["Total mass = 4 + 6 = 10 kg.", "a = F_net / m_total = 50 / 10."],
                 "F_net = m_total × a -> 50 = (4 + 6)a -> a = 5 m/s²")
            ]
        },
        {
            "paper_id": "newt_p3",
            "title": "DBE Nov 2021 Paper 1 (Q4)",
            "image_url": "/static/papers/newt_nov2021_q4.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q4.1] Planet X has twice the mass of Earth and the same radius as Earth. If a rock weighs 500 N on Earth, calculate its weight on Planet X in N.", "numeric", "1000",
                 ["Fg = G·M·m / r².", "Doubling M doubles Fg."],
                 "Fg(Planet X) = 2 × 500 = 1000 N")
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
