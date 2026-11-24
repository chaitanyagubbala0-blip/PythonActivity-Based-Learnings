# Problem 04: Employee Payroll and Deduction Analysis

## 1. Problem Statement
Develop an Employee Payroll and Deduction Analysis system that calculates each employee's gross salary from basic pay, allowances (HRA, DA, and Travel Allowance), overtime earnings, and performance-based incentives. The system must apply fixed and progressive slab-based deductions (Provident Fund, Professional Tax, and Progressive Income Tax), generate a formatted two-column salary statement (payslip) with a visual take-home ratio bar for each employee, and output a company-wide payroll summary.

---

## 2. Objectives
- Model multi-component earnings and progressive marginal tax brackets using arithmetic operators and conditional statements.
- Store complete employee payroll breakdowns in tuples and unpack them cleanly for payslip generation.
- Generate aligned, boxed two-column salary statements and a visual take-home percentage bar using string formatting and character repetition.
- Aggregate gross pay, deductions, and net pay across all employees.

---

## 3. Assumptions
1. **Earnings Structure**:
   - **HRA**: `20%` of Basic Pay
   - **DA**: `15%` of Basic Pay
   - **Travel Allowance (TA)**: Fixed `Rs. 2,500.00`
   - **Overtime Pay**: `overtime_hours * (Basic Pay / 160) * 1.5` (based on 160 monthly working hours, capped at `0–40` OT hours)
   - **Performance Incentive**: Rating `A` = `12%` of Basic; `B` = `6%` of Basic; `C` = `0%`.
2. **Deductions Structure**:
   - **Provident Fund (PF)**: `12%` of Basic Pay
   - **Professional Tax**: `Rs. 200.00` if `Gross Salary > Rs. 15,000.00`, else `Rs. 0.00`
   - **Progressive Monthly Income Tax on Gross Salary**:
     - `<= Rs. 25,000`: `0%`
     - `Rs. 25,001 – Rs. 50,000`: `5%` on amount above `25,000`
     - `Rs. 50,001 – Rs. 100,000`: `10%` on amount above `50,000` (`+ Rs. 1,250` from lower slab)
     - `> Rs. 100,000`: `20%` on amount above `100,000` (`+ Rs. 6,250` from lower slabs).

---

## 4. Algorithm
1. **Start** and display earnings and deduction policy rules.
2. Input `num_emp` (`> 0`) and initialize `payroll_list = []` and company totals.
3. **Loop** `i` from `0` to `num_emp - 1`:
   - Input and validate `emp_id`, `name`, `dept`, `basic` (`> 0`), `ot_hours` (`0..40`), and `rating` (`A`/`B`/`C`).
   - Compute `hra`, `da`, `ta`, `overtime_pay`, `incentive`, and `gross`.
   - Compute `pf = basic * 0.12` and `prof_tax` (`200` if `gross > 15000`).
   - Compute progressive `income_tax` across the 4 marginal slabs.
   - Compute `total_ded = pf + prof_tax + income_tax` and `net_salary = gross - total_ded`.
   - Store all values in an employee tuple and append to `payroll_list`; accumulate company totals.
4. **Loop** over `payroll_list` and unpack each tuple to print a 78-column two-column payslip with a 10-segment take-home bar (`#` and `-`).
5. Print the Company Payroll Summary table and grand totals.
6. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input num_emp/]
    B --> C{More employees?}
    C -- Yes --> D[/Input emp_id, name, dept, basic, ot_hours, rating/]
    D --> E[Calculate HRA, DA, TA, Overtime & Rating Incentive]
    E --> F[Compute Gross Salary]
    F --> G[Calculate PF 12% & Prof Tax]
    G --> H{Gross Tax Slab?}
    H -- "<=25k" --> I1[Tax = 0]
    H -- "25k-50k" --> I2[5% above 25k]
    H -- "50k-100k" --> I3[1250 + 10% above 50k]
    H -- ">100k" --> I4[6250 + 20% above 100k]
    I1 --> J[Compute Total Deductions & Net Salary]
    I2 --> J
    I3 --> J
    I4 --> J
    J --> K[Append tuple to payroll_list]
    K --> C
    C -- No --> L[/Print Boxed Payslips & Company Payroll Summary/]
    L --> M([End])
```

### ASCII Flowchart
```text
+---------------------------------------+
|                 START                 |
+---------------------------------------+
                    |
                    v
+---------------------------------------+
| INPUT num_emp (> 0)                   |
+---------------------------------------+
                    |
                    v
      /---------------------------\
      | For each employee 1..N    |
      \---------------------------/
                    |
                    v
+---------------------------------------+
| Input emp_id, name, dept, basic,      |
| ot_hours (0-40), rating (A/B/C)       |
| Compute HRA, DA, TA, OT, Incentive    |
| -> Gross Salary                       |
+---------------------------------------+
                    |
                    v
+---------------------------------------+
| Compute PF (12%), Prof Tax (>15k),    |
| and Progressive Slab Income Tax       |
| Net Salary = Gross - Total Deductions |
| Store tuple in payroll_list           |
+---------------------------------------+
                    |
                    v
+---------------------------------------+
| Print Boxed Two-Column Payslips       |
| with Take-Home Ratio Visual Bar       |
| + Company Payroll Summary Table       |
+---------------------------------------+
                    |
                    v
+---------------------------------------+
|                  END                  |
+---------------------------------------+
```

---

## 6. Pseudocode
```text
BEGIN
    INPUT num_emp (> 0)
    SET payroll_list = [], total_gross = 0, total_ded = 0, total_net = 0

    FOR i = 0 TO num_emp - 1 DO
        INPUT emp_id, name, dept, basic (> 0), ot_hours (0..40), rating (A/B/C)
        hra = basic * 0.20
        da = basic * 0.15
        ta = 2500.00
        overtime_pay = ot_hours * (basic / 160.0) * 1.5
        IF rating == "A" THEN incentive = basic * 0.12
        ELSE IF rating == "B" THEN incentive = basic * 0.06
        ELSE incentive = 0

        gross = basic + hra + da + ta + overtime_pay + incentive
        pf = basic * 0.12
        prof_tax = 200 IF gross > 15000 ELSE 0

        IF gross > 100000 THEN
            income_tax = (gross - 100000) * 0.20 + 50000 * 0.10 + 25000 * 0.05
        ELSE IF gross > 50000 THEN
            income_tax = (gross - 50000) * 0.10 + 25000 * 0.05
        ELSE IF gross > 25000 THEN
            income_tax = (gross - 25000) * 0.05
        ELSE
            income_tax = 0
        END IF

        total_ded = pf + prof_tax + income_tax
        net_salary = gross - total_ded
        APPEND employee tuple TO payroll_list
        UPDATE company totals
    END FOR

    FOR EACH rec IN payroll_list DO
        UNPACK rec AND PRINT formatted payslip box + ratio bar
    END FOR
    PRINT company payroll summary table
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Three employees spanning `>100k`, `25k–50k`, and `<25k` tax slabs | `EMP101` Nikhil (`75000`, `10h`, `A`), `EMP102` Priya (`32000`, `4h`, `B`), `EMP103` Sandeep (`14000`, `0h`, `C`) | Nikhil Gross `119781.25` / Net `100375.00`; Priya Gross `48820.00` / Net `43589.00`; Sandeep Gross `21400.00` / Net `19520.00`; Company Net `163484.00` | Nikhil Net `100375.00`; Priya Net `43589.00`; Sandeep Net `19520.00`; Total Gross `190001.25`, Ded `26517.25`, Net `163484.00` | **PASS** |
| **TC-02** | High-earner `>150k` gross & mid-senior `75k` gross | `EMP205` Kavitha (`95000`, `20h`, `A`), `EMP206` Manoj (`48000`, `12h`, `B`) | Kavitha Gross `159962.50`, Ded `29842.50`, Net `130120.00`; Manoj Gross `75580.00`, Ded `9768.00`, Net `65812.00`; Total Net `195932.00` | Kavitha Net `130120.00` (`81.3%`); Manoj Net `65812.00` (`87.1%`); Total Gross `235542.50`, Ded `39610.50`, Net `195932.00` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Multi-Slab Payroll Processing
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: High-Earner Bracket & Overtime Processing
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Employee Payroll and Deduction Analysis system automates gross salary calculation, marginal tax slab evaluation, and corporate payroll aggregation without using dictionaries or functions. Its structured tuple storage and side-by-side boxed payslips provide clear, audit-ready breakdowns of both earnings and progressive deductions.
