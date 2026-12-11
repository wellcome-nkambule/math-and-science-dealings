# past_papers_g11.py

EXAM_PAPERS_P1 = {
    "1. Vectors in Two Dimensions": [
        {
            "paper_id": "vec_p1",
            "title": "DBE Nov 2023 Paper 1 (Q2)",
            "image_url": "/static/papers/vec_nov2023_q2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2023 P1 Q2.1] Two perpendicular forces of 60 N East and 80 N North act simultaneously on a block. Calculate the magnitude of the resultant force in N.", "numeric", "100",
                 ["Forces are perpendicular (90°).", "R = √(60² + 80²)."],
                 "R = √(60² + 80²) = √(3600 + 6400) = √10000 = 100 N"),
                (4, "[DBE Nov 2023 P1 Q2.2] Calculate the direction (angle θ in degrees North of East) of the resultant force (round to 2 decimal places).", "numeric", "53.13",
                 ["Use tan(θ) = Fy / Fx = 80 / 60.", "θ = tan⁻¹(80 / 60)."],
                 "tan(θ) = 80 / 60 = 1,333 -> θ = 53,13° North of East")
            ]
        },
        {
            "paper_id": "vec_p2",
            "title": "DBE Nov 2022 Paper 1 (Q2)",
            "image_url": "/static/papers/vec_nov2022_q2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2022 P1 Q2.1] A force of 120 N acts at an angle of 35° above the positive x-axis. Calculate the magnitude of the horizontal component (Fx) in N (round to 2 decimal places).", "numeric", "98.30",
                 ["Use Fx = F·cos(θ).", "Fx = 120 × cos(35°)."],
                 "Fx = F·cos(θ) = 120 × cos(35°) = 98,30 N"),
                (4, "[DBE Nov 2022 P1 Q2.2] Calculate the magnitude of the vertical component (Fy) of the 120 N force in N (round to 2 decimal places).", "numeric", "68.83",
                 ["Use Fy = F·sin(θ).", "Fy = 120 × sin(35°)."],
                 "Fy = F·sin(θ) = 120 × sin(35°) = 68,83 N")
            ]
        },
        {
            "paper_id": "vec_p3",
            "title": "Gauteng Prelim / Exemplar P1 (Q2)",
            "image_url": "/static/papers/vec_exemplar_q2.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (5, "[Exemplar P1 Q2.1] A 200 N block hangs in equilibrium from two ropes making angles of 30° and 60° with the horizontal ceiling. Calculate the tension in the 30° rope in N.", "numeric", "100",
                 ["In equilibrium, T1 = W·sin(30°) for perpendicular ropes.", "T1 = 200 × sin(30°)."],
                 "T1 = 200 × sin(30°) = 100 N")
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
            "title": "DBE Nov 2021 Paper 1 (Q4)",
            "image_url": "/static/papers/newt_nov2021_q4.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q4.1] Planet X has twice the mass of Earth and the same radius as Earth. If a rock weighs 500 N on Earth, calculate its weight on Planet X in N.", "numeric", "1000",
                 ["Fg = G·M·m / r².", "Doubling M doubles Fg."],
                 "Fg(Planet X) = 2 × 500 = 1000 N")
            ]
        },
        {
            "paper_id": "newt_p3",
            "title": "DBE Nov 2020 Paper 1 (Q3)",
            "image_url": "/static/papers/newt_nov2020_q3.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (5, "[DBE Nov 2020 P1 Q3.3] A 4 kg block and a 6 kg block connected by a light inextensible string are pulled on a frictionless surface by a 50 N horizontal force. Calculate the acceleration of the system in m/s².", "numeric", "5",
                 ["Total mass = 4 + 6 = 10 kg.", "a = F_net / m_total = 50 / 10."],
                 "F_net = m_total × a -> 50 = (4 + 6)a -> a = 5 m/s²")
            ]
        }
    ],
    "5. Geometrical Optics": [
        {
            "paper_id": "opt_p1",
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
            "paper_id": "opt_p2",
            "title": "DBE Nov 2021 Paper 1 (Q5)",
            "image_url": "/static/papers/opt_nov2021_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q5.3] Calculate the speed of light (in m/s) inside diamond of refractive index n = 2,42 (use c = 3,00 × 10⁸ m/s; enter like 1.24e8).", "numeric", "1.24e8",
                 ["Use n = c / v -> v = c / n.", "v = (3,00 × 10⁸) / 2,42."],
                 "v = (3,00 × 10⁸) / 2,42 = 1,24 × 10⁸ m/s")
            ]
        },
        {
            "paper_id": "opt_p3",
            "title": "DBE Nov 2020 Paper 1 (Q5)",
            "image_url": "/static/papers/opt_nov2020_q5.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2020 P1 Q5.2] Calculate the critical angle (in degrees) for a glass-air boundary where n(glass) = 1,50 and n(air) = 1,00 (round to 2 decimal places).", "numeric", "41.81",
                 ["sin(θc) = n2 / n1 = 1,00 / 1,50.", "θc = sin⁻¹(0,6667)."],
                 "sin(θc) = 1,00 / 1,50 = 0,6667 -> θc = 41,81°")
            ]
        }
    ],
    "6. 2D and 3D Wavefronts": [
        {
            "paper_id": "wav_p1",
            "title": "DBE Nov 2020 Paper 1 (Q6)",
            "image_url": "/static/papers/wav_nov2020_q6.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[DBE Nov 2020 P1 Q6.2] Monochromatic light of wavelength 600 nm (6,0 × 10⁻⁷ m) passes through a single slit of width 3,0 × 10⁻⁵ m. Calculate the ratio λ / w.", "numeric", "0.02",
                 ["Divide λ by w.", "(6,0 × 10⁻⁷) / (3,0 × 10⁻⁵)."],
                 "λ / w = (6,0 × 10⁻⁷) / (3,0 × 10⁻⁵) = 0,02")
            ]
        },
        {
            "paper_id": "wav_p2",
            "title": "DBE Nov 2019 Paper 1 (Q6)",
            "image_url": "/static/papers/wav_nov2019_q6.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[DBE Nov 2019 P1 Q6.1] Red light (λ = 700 nm) and blue light (λ = 450 nm) pass through the same slit. Which colour produces a WIDER central bright band?", "text", "red",
                 ["Degree of diffraction is directly proportional to wavelength λ.", "Longer wavelength = broader central maximum."],
                 "Red light (longer wavelength λ results in greater diffraction)")
            ]
        },
        {
            "paper_id": "wav_p3",
            "title": "DBE Exemplar Paper 1 (Q6)",
            "image_url": "/static/papers/wav_exemplar_q6.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (3, "[Exemplar P1 Q6.2] State the name of the principle which states that every point on a wavefront acts as a source of secondary wavelets.", "text", "huygens",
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
            "paper_id": "mag_p2",
            "title": "DBE Nov 2021 Paper 1 (Q8)",
            "image_url": "/static/papers/mag_nov2021_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2021 P1 Q8.1] A flat rectangular loop of area 0,05 m² is placed perpendicular (θ = 0°) to a uniform magnetic field of 0,4 T. Calculate the magnetic flux through the loop in Wb.", "numeric", "0.02",
                 ["Φ = B·A·cos(0°).", "0,4 × 0,05 × 1."],
                 "Φ = 0,4 × 0,05 = 0,02 Wb")
            ]
        },
        {
            "paper_id": "mag_p3",
            "title": "DBE Nov 2020 Paper 1 (Q8)",
            "image_url": "/static/papers/mag_nov2020_q8.png",
            "youtube_url": "https://youtube.com",
            "questions": [
                (4, "[DBE Nov 2020 P1 Q8.2] A 100-turn solenoid experiences a magnetic flux change from 0,015 Wb to 0,005 Wb in 0,5 s. Calculate the magnitude of the induced emf in V.", "numeric", "2",
                 ["ΔΦ = 0,005 - 0,015 = -0,010 Wb.", "|ε| = 100 × (0,010 / 0,5)."],
                 "|ε| = 100 × 0,02 = 2 V")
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
