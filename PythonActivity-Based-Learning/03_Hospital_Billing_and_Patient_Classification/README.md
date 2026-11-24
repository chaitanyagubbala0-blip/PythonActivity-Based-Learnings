# Problem 03: Hospital Billing and Patient Classification

## 1. Problem Statement
Build a Hospital Billing and Patient Classification system that processes consultation fees, itemized diagnostic test charges, and treatment/procedure costs for multiple patients. The system must enforce strict billing validation constraints, apply conditional policy concessions (Senior Citizen, BPL, and Hospital Staff) subject to a maximum concession cap, deduct insurance coverage, generate boxed patient invoices, and classify every patient according to a predefined payment policy.

---

## 2. Objectives
- Validate domain constraints (`age` in `0..120`, `consultation >= Rs. 100`, non-negative charges, `insurance` in `0..80%`) using `while` loops.
- Compute multi-component hospital bills and conditional concessions with an upper policy cap (`40%` of gross bill).
- Classify patients into actionable settlement categories using multi-branch `if/elif/else` rules.
- Store patient billing records as tuples and render boxed invoices plus a clinic-wide summary table using string formatting.

---

## 3. Assumptions
1. Valid input constraints enforced at entry:
   - Patient Age: `0` to `120` years
   - Minimum Consultation Fee: `Rs. 100.00`
   - Diagnostic test charges & treatment charges: `>= 0`
   - Insurance Coverage: `0%` to `80%` (applied on post-concession amount)
2. Conditional Concession Policy:
   - **BPL**: `35%` off total Gross Bill
   - **Staff**: `25%` off Consultation + Diagnostic charges
   - **Senior** (`age >= 60` or `Senior` category): `20%` off Diagnostic + Treatment charges
   - **Maximum Combined Concession Cap**: Capped at `40%` of Gross Bill.
3. Patient Payment Classification Rules (evaluated in priority order):
   1. `Zero-Balance / Fully Covered`: `net_payable == 0`
   2. `Subsidized Care`: `concession >= 25%` of gross bill
   3. `Standard Outpatient`: `days_admitted == 0` and `net_payable <= Rs. 5,000`
   4. `High-Value Inpatient`: `days_admitted > 0` and `net_payable > Rs. 25,000`
   5. `Installment Eligible`: `net_payable > Rs. 15,000`
   6. `Regular Settlement`: All other cases.

---

## 4. Algorithm
1. **Start** and display hospital billing policy & validation constraints.
2. Input `num_patients` (`> 0`) and initialize `patient_records = []`, `total_hospital_revenue = 0`, `total_concessions_given = 0`.
3. **Loop** through each patient `1..num_patients`:
   - Input and validate `p_name`, `age`, `cat_choice`, `days`, `consult` (`>= 100`), `num_tests`, each test's cost, `treat`, and `ins_pct` (`0..80`).
   - Compute `gross = consult + diag_total + treat`.
   - Accumulate `concession` based on `cat_choice` and `age >= 60`.
   - Enforce `max_cap = gross * 0.40`; if `concession > max_cap`, set `concession = max_cap` and `cap_applied = True`.
   - Compute `after_concession = gross - concession`, `insurance_amt = after_concession * (ins_pct / 100)`, and `net_payable = after_concession - insurance_amt`.
   - Classify patient into one of the 6 payment categories.
   - Store patient tuple in `patient_records` and update aggregate totals.
4. **Loop** over `patient_records` to print a formatted 78-column boxed invoice for each patient.
5. Print the consolidated Patient Classification Summary table and total revenue/concession metrics.
6. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input num_patients/]
    B --> C{More patients?}
    C -- Yes --> D[/Input & Validate name, age, category, days, consult>=100, tests, treat, ins 0-80%/]
    D --> E[Compute gross = consult + diag_total + treat]
    E --> F[Apply BPL/Staff/Senior Concessions]
    F --> G{Concession > 40% of gross?}
    G -- Yes --> H[Cap concession at 40% & flag cap_applied]
    G -- No --> I[Keep calculated concession]
    H --> J[Deduct Insurance & Compute net_payable]
    I --> J
    J --> K[Classify Patient per Payment Policy]
    K --> L[Append tuple to patient_records]
    L --> C
    C -- No --> M[/Print Boxed Patient Invoices & Summary Table/]
    M --> N([End])
```

### ASCII Flowchart
```text
+-----------------------------------------+
|                  START                  |
+-----------------------------------------+
                     |
                     v
+-----------------------------------------+
| INPUT num_patients (> 0)                |
+-----------------------------------------+
                     |
                     v
       /---------------------------\
       | For each patient 1..N     |
       \---------------------------/
                     |
                     v
+-----------------------------------------+
| Input & Validate age, category, days,   |
| consult (>=100), diagnostic tests,      |
| treatment charges, insurance (0-80%)    |
+-----------------------------------------+
                     |
                     v
+-----------------------------------------+
| gross = consult + diag_total + treat    |
| Compute BPL / Staff / Senior concession |
| Cap concession at <= 40% of gross       |
| Deduct insurance -> net_payable         |
| Determine payment classification        |
| Append tuple to patient_records         |
+-----------------------------------------+
                     |
                     v
+-----------------------------------------+
| Print Boxed Invoice per Patient +       |
| Clinic Classification Summary Table     |
+-----------------------------------------+
                     |
                     v
+-----------------------------------------+
|                   END                   |
+-----------------------------------------+
```

---

## 6. Pseudocode
```text
BEGIN
    INPUT num_patients (> 0)
    SET patient_records = [], total_revenue = 0, total_concessions = 0

    FOR idx = 0 TO num_patients - 1 DO
        INPUT p_name, age (0..120), cat_choice (General/Senior/BPL/Staff), days (>= 0)
        INPUT consult (>= 100), num_tests (>= 0)
        diag_total = 0
        FOR t = 1 TO num_tests DO
            INPUT t_cost (>= 0)
            diag_total += t_cost
        END FOR
        INPUT treat (>= 0), ins_pct (0..80)

        gross = consult + diag_total + treat
        concession = 0
        IF cat_choice == "BPL" THEN concession += gross * 0.35
        IF cat_choice == "STAFF" THEN concession += (consult + diag_total) * 0.25
        IF age >= 60 OR cat_choice == "SENIOR" THEN concession += (diag_total + treat) * 0.20

        IF concession > gross * 0.40 THEN
            concession = gross * 0.40
            cap_applied = TRUE
        ELSE
            cap_applied = FALSE
        END IF

        after_conc = gross - concession
        insurance_amt = after_conc * (ins_pct / 100)
        net_payable = after_conc - insurance_amt

        CLASSIFY p_class based on net_payable, concession/gross %, and days
        APPEND patient tuple TO patient_records
        total_revenue += net_payable
        total_concessions += concession
    END FOR

    PRINT boxed invoice for each record in patient_records
    PRINT summary table, total_concessions, total_revenue
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Senior inpatient with insurance + BPL outpatient | `2` patients: Suresh (`68`, `Senior`, `4d`, `500`, tests `1200+1800`, treat `32000`, ins `50%`); Kiranmai (`34`, `BPL`, `0d`, `200`, test `800`, treat `1500`, ins `0%`) | Suresh: Gross `35500`, Conc `7000`, Net `14250` (`Regular Settlement`); Kiranmai: Gross `2500`, Conc `875`, Net `1625` (`Subsidized Care`); Total Net `15875.00` | Suresh: Net `14250.00` (`Regular Settlement`); Kiranmai: Net `1625.00` (`Subsidized Care`); Total Concessions `7875.00`, Net `15875.00` | **PASS** |
| **TC-02** | Staff + Senior overlap hitting 40% concession cap + General installment case | `2` patients: Dr. Anita (`62`, `Staff`, `0d`, `400`, tests `2000+1500`, treat `2500`, ins `40%`); Praveen (`29`, `General`, `2d`, `300`, test `2500`, treat `22000`, ins `0%`) | Anita: Gross `6400`, Conc `2175` (Senior+Staff = `2175 < 2560`), Net `2535` (`Subsidized Care`); Praveen: Net `24800` (`Installment Eligible`); Total Net `27335.00` | Anita: Conc `2175.00`, Net `2535.00` (`Subsidized Care`); Praveen: Net `24800.00` (`Installment Eligible`); Total Net `27335.00` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Senior Inpatient & BPL Outpatient
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Staff + Senior Concession & Installment Eligible Patient
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Hospital Billing and Patient Classification system demonstrates reliable enforcement of healthcare billing rules, input constraints, concession caps, and payment-policy segmentation using only core Python constructs. Its boxed invoice output and consolidated summary table make it straightforward to verify patient charges and institutional concessions.
