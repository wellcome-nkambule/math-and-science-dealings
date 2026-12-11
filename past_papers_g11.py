# past_papers_g11.py
# Format per question: (marks, prompt, answer_type, correct_answer, hints, full_solution)

PAST_PAPERS_G11 = {
    # ==========================================
    # GRADE 11 PHYSICAL SCIENCES (PAPER 1)
    # ==========================================
    "1. Vectors in Two Dimensions": [
        (4,
         "[DBE Nov 2022 P1 Q2.1] A force of 120 N acts at an angle of 35° above the positive x-axis. Calculate the magnitude of the horizontal component (Fx) in N (round to 2 decimal places).",
         "numeric", "98.30",
         ["Use Fx = F·cos(θ).", "Fx = 120 × cos(35°)."],
         "Fx = F·cos(θ) = 120 × cos(35°) = 98,30 N"),
        (5,
         "[DBE Nov 2023 P1 Q2.2] A block is pulled by two horizontal forces: 60 N East and 80 N North. Calculate the magnitude of the resultant force in N.",
         "numeric", "100",
         ["The forces are perpendicular (90° apart).", "R = √(60² + 80²)."],
         "R = √(60² + 80²) = √(3600 + 6400) = √10000 = 100 N"),
    ],
    "2. Newton's Laws & Gravitation": [
        (4,
         "[DBE Nov 2023 P1 Q3.2] A 15 kg crate rests on a rough horizontal surface with a coefficient of kinetic friction μk = 0,25. Calculate the magnitude of the kinetic frictional force in N (use g = 9,8 m/s²).",
         "numeric", "36.75",
         ["On a horizontal surface, Normal force N = m·g = 15 × 9,8.", "fk = μk × N = 0,25 × 147."],
         "N = 15 × 9,8 = 147 N -> fk = 0,25 × 147 = 36,75 N"),
        (4,
         "[DBE Nov 2021 P1 Q4.1] Planet X has twice the mass of Earth and the same radius as Earth. If a rock weighs 500 N on Earth, calculate its weight on Planet X in N.",
         "numeric", "1000",
         ["Fg = G·M·m / r².", "Since M doubles and r is unchanged, Fg is multiplied by 2."],
         "Fg(Planet X) = 2 × 500 = 1000 N"),
    ],
    "5. Geometrical Optics": [
        (4,
         "[DBE Nov 2022 P1 Q5.2] Light travels from air (n1 = 1,00) into glass (n2 = 1,52) at an angle of incidence of 40°. Calculate the angle of refraction in degrees (round to 2 decimal places).",
         "numeric", "25.02",
         ["Use Snell's Law: n1·sin(θ1) = n2·sin(θ2).", "sin(θ2) = (1,00 × sin(40°)) / 1,52."],
         "1,00 × sin(40°) = 1,52 × sin(θ2) -> sin(θ2) = 0,4229 -> θ2 = 25,02°"),
    ],
    "6. 2D and 3D Wavefronts": [
        (3,
         "[DBE Nov 2020 P1 Q6.2] Monochromatic light of wavelength 600 nm (6,0 × 10⁻⁷ m) passes through a single slit of width 3,0 × 10⁻⁵ m. Calculate the diffraction ratio λ / w.",
         "numeric", "0.02",
         ["Divide wavelength λ by slit width w.", "(6,0 × 10⁻⁷) / (3,0 × 10⁻⁵)."],
         "λ / w = (6,0 × 10⁻⁷) / (3,0 × 10⁻⁵) = 0,02"),
    ],
    "9. Electrostatics": [
        (4,
         "[DBE Nov 2023 P1 Q7.2] Two point charges, Q1 = +4 μC (4 × 10⁻⁶ C) and Q2 = -6 μC (6 × 10⁻⁶ C), are 0,3 m apart in a vacuum. Calculate the magnitude of the electrostatic force between them in N (k = 9,0 × 10⁹).",
         "numeric", "2.4",
         ["Use Coulomb's Law: F = k·|Q1·Q2| / r².", "F = (9,0 × 10⁹ × 4 × 10⁻⁶ × 6 × 10⁻⁶) / (0,3)²."],
         "F = 0,216 / 0,09 = 2,4 N"),
    ],
    "10. Electromagnetism": [
        (4,
         "[DBE Nov 2022 P1 Q8.2] A circular coil of 50 turns experiences a change in magnetic flux of 0,04 Wb in 0,2 s. Calculate the magnitude of the induced emf in V.",
         "numeric", "10",
         ["Use Faraday's Law: |ε| = N · (ΔΦ / Δt).", "|ε| = 50 × (0,04 / 0,2)."],
         "|ε| = 50 × 0,2 = 10 V"),
    ],
    "11. Electric Circuits": [
        (4,
         "[DBE Nov 2023 P1 Q9.1] A battery of emf 12 V and internal resistance 0,5 Ω is connected to an external resistor of 5,5 Ω. Calculate the current in the circuit in A.",
         "numeric", "2",
         ["Use ε = I(R + r).", "12 = I(5,5 + 0,5)."],
         "I = 12 / (5,5 + 0,5) = 12 / 6 = 2 A"),
    ],

    # ==========================================
    # GRADE 11 CHEMISTRY (PAPER 2)
    # ==========================================
    "3. Atomic Combinations": [
        (2,
         "[DBE Nov 2023 P2 Q2.1] State the molecular shape of a water (H₂O) molecule according to VSEPR theory.",
         "text", "angular",
         ["Oxygen has 2 bonding pairs and 2 lone pairs (AX₂E₂).", "The lone pairs bend the molecule."],
         "Angular (also accepted: bent)"),
    ],
    "4. Intermolecular Forces": [
        (2,
         "[DBE Nov 2022 P2 Q3.1] Name the strongest type of intermolecular force present between liquid NH₃ molecules.",
         "text", "hydrogen bonding",
         ["NH₃ has hydrogen atoms bonded directly to a highly electronegative nitrogen atom.", "This forms a special strong dipole interaction."],
         "Hydrogen bonding"),
    ],
    "7. Ideal Gases": [
        (4,
         "[DBE Nov 2023 P2 Q4.2] A sample of gas occupies 4,0 dm³ at a pressure of 100 kPa. Calculate its new volume in dm³ if the pressure increases to 250 kPa at constant temperature.",
         "numeric", "1.6",
         ["Use Boyle's Law: p1·V1 = p2·V2.", "100 × 4,0 = 250 × V2."],
         "V2 = (100 × 4,0) / 250 = 1,6 dm³"),
    ],
    "8. Quantitative Aspects of Chemical Change": [
        (3,
         "[DBE Nov 2023 P2 Q5.1] Calculate the number of moles in 22 g of carbon dioxide (CO₂). (Molar mass: C = 12 g/mol, O = 16 g/mol)",
         "numeric", "0.5",
         ["First calculate M(CO₂) = 12 + 2(16) = 44 g/mol.", "Then use n = m / M = 22 / 44."],
         "M(CO₂) = 44 g/mol -> n = 22 / 44 = 0,5 mol"),
    ],
    "12. Energy and Chemical Change": [
        (3,
         "[DBE Nov 2021 P2 Q6.2] In a chemical reaction, the energy of the reactants is 150 kJ/mol and the energy of the products is 90 kJ/mol. Calculate ΔH in kJ/mol.",
         "numeric", "-60",
         ["Use ΔH = E(products) - E(reactants).", "90 - 150."],
         "ΔH = 90 - 150 = -60 kJ/mol (Exothermic)"),
    ],
    "13. Acids, Bases & Redox Reactions": [
        (2,
         "[DBE Nov 2023 P2 Q7.1] Write the chemical formula for the conjugate base of H₂SO₄.",
         "text", "hso4-",
         ["An acid forms its conjugate base by donating ONE proton (H⁺).", "Remove one H⁺ from H₂SO₄."],
         "HSO₄⁻"),
        (3,
         "[DBE Nov 2022 P2 Q8.1] Determine the oxidation number of manganese (Mn) in the permanganate ion (MnO₄⁻).",
         "numeric", "7",
         ["Each O atom has an oxidation number of -2 (4 × -2 = -8).", "x + (-8) = -1."],
         "x + 4(-2) = -1 -> x - 8 = -1 -> x = +7"),
    ],
    "14. The Lithosphere": [
        (2,
         "[DBE Nov 2020 P2 Q9.1] Name the process used to extract gold from crushed ore using a sodium cyanide (NaCN) solution.",
         "text", "cyanidation",
         ["The name comes from the cyanide chemical used to dissolve the gold.", "Starts with 'cyanid...'"],
         "Cyanidation (or cyanide leaching)"),
    ],
}
