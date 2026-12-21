# past_papers_g10.py

EXAM_PAPERS_G10 = {
    # ==================== PHYSICS (PAPER 1) ====================
    "1. Transverse Pulses & Waves": [
        {
            "paper_id": "g10_phys_wav1",
            "title": "Grade 10 Paper 1 (Q2 - Transverse Wave Profile & Superposition)",
            "image_url": "/static/papers/g10_phys_transverse_wave.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] Define the term 'transverse wave'.",
                    "text",
                    "perpendicular",
                    [
                        "Compare the direction of vibration of the particles with the direction of wave motion.",
                        "Include the keyword 'perpendicular'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: A transverse wave is a wave in which the particles of the medium vibrate at right angles (perpendicular) to the direction of propagation of the wave. (✓✓)"
                ),
                (
                    3,
                    "[Q2.2] From the wave diagram, 3 complete waves span 1,8 m and take 0,6 s to pass a point. Calculate the frequency (in Hz) of the wave.",
                    "numeric",
                    "5",
                    [
                        "Frequency f = number of waves / time taken (or f = 1 / T).",
                        "f = 3 waves / 0,6 s."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• f = number of waves / Δt (✓)\n"
                    "• f = 3 / 0,6 (✓)\n"
                    "• f = 5 Hz (✓)"
                ),
                (
                    3,
                    "[Q2.3] Calculate the speed (in m·s⁻¹) of this transverse wave.",
                    "numeric",
                    "3",
                    [
                        "First find wavelength λ = 1,8 m / 3 waves = 0,6 m.",
                        "Use v = f · λ = 5 × 0,6."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• λ = 1,8 / 3 = 0,6 m (✓)\n"
                    "• v = f · λ = (5)(0,6) (✓)\n"
                    "• v = 3 m·s⁻¹ (✓)"
                )
            ]
        }
    ],
    "5. Electric Circuits (G10)": [
        {
            "paper_id": "g10_phys_circ1",
            "title": "Grade 10 Paper 1 (Q8 - Series & Parallel Resistors)",
            "image_url": "/static/papers/g10_phys_circuits.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q8.1] Define the term 'potential difference'.",
                    "text",
                    "work done per unit positive charge",
                    [
                        "Use the formula V = W / Q as a guide.",
                        "Include 'work done per unit positive charge'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Potential difference across the ends of a conductor is the energy transferred (work done) per unit electric charge flowing through it (V = W/Q). (✓✓)"
                ),
                (
                    4,
                    "[Q8.2] A 4 Ω resistor and a 12 Ω resistor are connected in parallel, and this combination is connected in series with a 5 Ω resistor to a 16 V battery. Calculate the total resistance (in Ω) of the circuit.",
                    "numeric",
                    "8",
                    [
                        "First find parallel resistance Rp: 1/Rp = 1/4 + 1/12 = 4/12 → Rp = 3 Ω.",
                        "Add the series 5 Ω resistor: R_total = 3 + 5."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 1/Rp = 1/R1 + 1/R2 = 1/4 + 1/12 = 4/12 (✓)\n"
                    "• Rp = 12 / 4 = 3 Ω (✓)\n"
                    "• R_total = Rp + R_series = 3 + 5 = 8 Ω (✓✓)"
                ),
                (
                    3,
                    "[Q8.3] Calculate the main ammeter reading (in A) in this 16 V circuit.",
                    "numeric",
                    "2",
                    [
                        "Use Ohm's Law: I = V / R_total.",
                        "I = 16 / 8."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• I = V / R_total (✓)\n"
                    "• I = 16 / 8 (✓)\n"
                    "• I = 2 A (✓)"
                )
            ]
        }
    ],
    "6. Vectors, Scalars & Motion in 1D": [
        {
            "paper_id": "g10_phys_mot1",
            "title": "Grade 10 Paper 1 (Q9 - Equations of Motion & Velocity-Time Graph)",
            "image_url": "/static/papers/g10_phys_motion1d.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q9.1] Define the term 'acceleration'.",
                    "text",
                    "rate of change of velocity",
                    [
                        "Use a = Δv / Δt as a guide.",
                        "Rate of change of velocity."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Acceleration is the rate of change of velocity (a = Δv / Δt). (✓✓)"
                ),
                (
                    4,
                    "[Q9.2] A taxi travelling at 10 m·s⁻¹ accelerates uniformly at 2 m·s⁻² for 6 s. Calculate the distance (in m) covered during this 6 s interval.",
                    "numeric",
                    "96",
                    [
                        "Use Δx = vi·Δt + ½·a·Δt² with vi = 10, a = 2, Δt = 6.",
                        "Δx = (10)(6) + 0,5(2)(6)² = 60 + 36."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Δx = vi·Δt + ½·a·Δt² (✓)\n"
                    "• Δx = (10)(6) + ½(2)(6)² (✓✓)\n"
                    "• Δx = 60 + 36 = 96 m (✓)"
                )
            ]
        }
    ],
    "7. Mechanical Energy": [
        {
            "paper_id": "g10_phys_eng1",
            "title": "Grade 10 Paper 1 (Q10 - Conservation of Mechanical Energy on Rollercoaster)",
            "image_url": "/static/papers/g10_phys_mech_energy.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q10.1] State the law of conservation of mechanical energy in words.",
                    "text",
                    "isolated system remains constant",
                    [
                        "Total mechanical energy (Ep + Ek) in an isolated/closed system...",
                        "...remains constant in the absence of friction/air resistance."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The total mechanical energy (sum of gravitational potential energy and kinetic energy) in an isolated system remains constant. (✓✓)"
                ),
                (
                    4,
                    "[Q10.2] A 50 kg rollercoaster cart starts from rest at a height of 20 m on a frictionless track. Calculate its speed (in m·s⁻¹) at the bottom of the track (g = 9,8 m·s⁻²; round to 2 decimal places).",
                    "numeric",
                    "19.80",
                    [
                        "Set Ep(top) + Ek(top) = Ep(bottom) + Ek(bottom): m·g·h + 0 = 0 + ½·m·v².",
                        "v = √(2·g·h) = √(2 × 9,8 × 20) = √392."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• (Ep + Ek)_top = (Ep + Ek)_bottom (✓)\n"
                    "• (50)(9,8)(20) + 0 = 0 + ½(50)v² (✓✓)\n"
                    "• 9 800 = 25v² → v² = 392 → v = 19,80 m·s⁻¹ (✓)"
                )
            ]
        }
    ],
    # ==================== CHEMISTRY (PAPER 2) ====================
    "2. States of Matter & Kinetic Theory": [
        {
            "paper_id": "g10_chem_heat1",
            "title": "Grade 10 Paper 2 (Q2 - Heating Curve of Water)",
            "image_url": "/static/papers/g10_chem_heating_curve.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q2.1] Define the term 'boiling point'.",
                    "text",
                    "vapour pressure equals atmospheric pressure",
                    [
                        "Relate vapour pressure of the liquid to atmospheric/external pressure.",
                        "Include 'temperature at which the vapour pressure of a substance equals atmospheric pressure'."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: The temperature at which the vapour pressure of a substance equals atmospheric (external) pressure. (✓✓)"
                ),
                (
                    3,
                    "[Q2.2] On a standard heating curve of pure ice starting at -10 °C and heated to 120 °C, at which temperature (in °C) does the first horizontal phase-change plateau occur?",
                    "numeric",
                    "0",
                    [
                        "Pure ice melts into liquid water at standard pressure at 0 °C.",
                        "The second horizontal plateau (boiling) occurs at 100 °C."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• First plateau (melting / fusion): 0 °C (solid + liquid phase in equilibrium). (✓✓✓)"
                )
            ]
        }
    ],
    "3. The Atom & Periodic Table": [
        {
            "paper_id": "g10_chem_atom1",
            "title": "Grade 10 Paper 2 (Q3 - Isotopes, Aufbau & Periodic Trends)",
            "image_url": "/static/papers/g10_chem_atom_isotopes.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    2,
                    "[Q3.1] Define the term 'isotopes'.",
                    "text",
                    "same number of protons",
                    [
                        "Isotopes belong to the same element, so they have the same atomic number (protons)...",
                        "...but different mass numbers (different numbers of neutrons)."
                    ],
                    "STEP-BY-STEP MEMO [2 marks]:\n"
                    "• Definition: Isotopes are atoms of the same element having the same number of protons, but different numbers of neutrons. (✓✓)"
                ),
                (
                    4,
                    "[Q3.2] Naturally occurring chlorine consists of 75% chlorine-35 and 25% chlorine-37. Calculate the relative atomic mass (Ar) of chlorine.",
                    "numeric",
                    "35.5",
                    [
                        "Multiply each isotope's mass by its percentage abundance and divide by 100.",
                        "Ar = [(75 × 35) + (25 × 37)] / 100."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• Ar = [(75 × 35) + (25 × 37)] / 100 (✓✓)\n"
                    "• Ar = (2 625 + 925) / 100 = 3 550 / 100 (✓)\n"
                    "• Ar = 35,5 (✓)"
                )
            ]
        }
    ],
    "6. Quantitative Aspects (Moles G10)": [
        {
            "paper_id": "g10_chem_mol1",
            "title": "Grade 10 Paper 2 (Q6 - Molar Mass, Empirical Formula & Water of Crystallisation)",
            "image_url": "/static/papers/g10_chem_moles.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (
                    3,
                    "[Q6.1] Calculate the molar mass (in g·mol⁻¹) of calcium carbonate (CaCO₃) (Ca = 40, C = 12, O = 16).",
                    "numeric",
                    "100",
                    [
                        "Add the atomic masses: M(CaCO₃) = 40 + 12 + 3(16).",
                        "40 + 12 + 48."
                    ],
                    "STEP-BY-STEP MEMO [3 marks]:\n"
                    "• M(CaCO₃) = 40 + 12 + 3(16) (✓✓)\n"
                    "• = 100 g·mol⁻¹ (✓)"
                ),
                (
                    4,
                    "[Q6.2] Calculate the number of formula units (particles) in 0,5 mol of CaCO₃ (use NA = 6,02 × 10²³ mol⁻¹; enter like 3.01e23).",
                    "numeric",
                    "3.01e23",
                    [
                        "Use N = n × NA.",
                        "0,5 × (6,02 × 10²³)."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• N = n · NA (✓)\n"
                    "• N = (0,5)(6,02 × 10²³) (✓✓)\n"
                    "• N = 3,01 × 10²³ formula units (✓)"
                ),
                (
                    4,
                    "[Q6.3] Hydrated copper(II) sulphate (CuSO₄·xH₂O) has a molar mass of 249,5 g·mol⁻¹ (M(CuSO₄) = 159,5 g·mol⁻¹). Calculate the value of x.",
                    "numeric",
                    "5",
                    [
                        "Set up: 159,5 + 18x = 249,5.",
                        "18x = 249,5 - 159,5 = 90 → x = 90 / 18."
                    ],
                    "STEP-BY-STEP MEMO [4 marks]:\n"
                    "• 159,5 + 18x = 249,5 (✓✓)\n"
                    "• 18x = 90 (✓)\n"
                    "• x = 5 (formula: CuSO₄·5H₂O) (✓)"
                )
            ]
        }
    ]
}

PAST_PAPERS_G10 = {
    topic_name: [q for paper in papers for q in paper["questions"]]
    for topic_name, papers in EXAM_PAPERS_G10.items()
}
