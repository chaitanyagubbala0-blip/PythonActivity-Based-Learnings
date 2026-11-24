# Problem 01: University Scholarship Allocation

## 1. Problem Statement
Design and implement a University Scholarship Allocation system that evaluates student applicants against multiple academic, attendance, and financial criteria (aggregate percentage, subject-wise minimum marks, attendance percentage, and annual family income). Eligible applicants must be ranked strictly in order of merit and need, with deterministic tie-breaking rules applied whenever two or more applicants achieve identical aggregate scores. Scholarship seats are allocated sequentially from the top of the ranked merit list, classifying remaining eligible candidates as waitlisted and documenting exact disqualification reasons for ineligible applicants.

---

## 2. Objectives
- Apply computational thinking to decompose scholarship eligibility, tie-breaking, and quota allocation into structured steps.
- Enforce multi-condition validation (`aggregate >= 75%`, `every subject >= 60`, `attendance >= 80%`, `income <= Rs. 500,000`) using conditional statements and loops.
- Store structured applicant records as tuples inside lists and process them via tuple unpacking.
- Implement a custom Bubble Sort with cascading tie-breaking rules without relying on external libraries or user-defined functions.
- Generate formatted tabular reports and an ASCII bar chart visualizing applicant aggregate performance.

---

## 3. Assumptions
1. Every applicant is evaluated across **5 fixed subjects**: Mathematics, Physics, Computer Science, English, and Chemistry (each scored out of 100).
2. Eligibility thresholds are fixed as:
   - Aggregate percentage `>= 75.0%`
   - Minimum mark in every individual subject `>= 60`
   - Attendance percentage `>= 80.0%`
   - Annual family income `<= Rs. 500,000`
3. Tie-breaking priority order for eligible applicants:
   1. Higher Aggregate Percentage
   2. Lower Annual Family Income
   3. Higher Attendance Percentage
   4. Higher Minimum Subject Score
   5. Alphabetical Order of Applicant Name
4. Scholarship tier award rules for top `K` ranked eligible applicants:
   - **100% Tuition Waiver** if `aggregate >= 90.0%` and `income <= Rs. 250,000`.
   - **50% Tuition Waiver** otherwise.
5. Inputs are valid numeric values of the expected type; out-of-range values (e.g., marks `< 0` or `> 100`) are re-prompted using `while` validation loops.

---

## 4. Algorithm
1. **Start** and display the scholarship eligibility rules and tie-breaking policy.
2. Read `total_seats` (`>= 0`) and `num_applicants` (`> 0`).
3. Initialize `subjects` tuple and two empty lists: `eligible_list` and `ineligible_list`.
4. **Loop** `idx` from `0` to `num_applicants - 1`:
   - Input `name`, `roll`, 5 subject marks (validating `0..100`), `attendance` (`0..100`), and `income` (`>= 0`).
   - Compute `total_marks`, `aggregate = total_marks / 5`, and `min_mark`.
   - Check all 4 eligibility conditions; collect failed rule tags in `reasons`.
   - If `len(reasons) == 0`, append tuple `(aggregate, income, attendance, min_mark, name, roll, marks)` to `eligible_list`.
   - Else join `reasons` into a string and append tuple `(name, roll, aggregate, min_mark, attendance, income, reason_str)` to `ineligible_list`.
5. **Sort** `eligible_list` using nested `for` loops (Bubble Sort):
   - Unpack adjacent tuples `j` and `j + 1`.
   - Compare `aggregate`, `income`, `attendance`, `min_mark`, and `name.lower()` sequentially to determine whether to swap.
6. **Display** the Ranked Eligible Applicants table:
   - Assign ranks `1..n_elig`.
   - If `rank <= total_seats`, mark `AWARDED (100% Waiver)` or `AWARDED (50% Waiver)`; otherwise mark `WAITLISTED`.
7. Generate an ASCII bar chart (`#` repeated `int(aggregate / 2.5)` times) for eligible applicants.
8. **Display** the Ineligible Applicants table with rejection reasons and print the overall allocation summary.
9. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input total_seats, num_applicants/]
    B --> C[Initialize eligible_list, ineligible_list]
    C --> D{More applicants?}
    D -- Yes --> E[/Input name, roll, 5 marks, attendance, income/]
    E --> F[Compute aggregate and min_mark]
    F --> G{Agg>=75, Min>=60, Att>=80, Inc<=500000?}
    G -- Yes --> H[Append tuple to eligible_list]
    G -- No --> I[Build reason_str & append to ineligible_list]
    H --> D
    I --> D
    D -- No --> J[Bubble Sort eligible_list with Tie-Break Rules]
    J --> K{Rank <= total_seats?}
    K -- Yes --> L[Assign AWARDED 100% or 50% Waiver]
    K -- No --> M[Assign WAITLISTED]
    L --> N[/Print Ranked Table, Bar Chart, Ineligible Table & Summary/]
    M --> N
    N --> O([End])
```

### ASCII Flowchart
```text
+-----------------------------------+
|               START               |
+-----------------------------------+
                  |
                  v
+-----------------------------------+
| INPUT total_seats, num_applicants |
+-----------------------------------+
                  |
                  v
     /--------------------------\
     | For each applicant i..N  |
     \--------------------------/
                  |
                  v
+-----------------------------------+
| Input name, roll, 5 marks,        |
| attendance, family income         |
| Compute aggregate & min_mark      |
+-----------------------------------+
                  |
                  v
    /---------------------------\
   /  All 4 Criteria Satisfied?  \
   \-----------------------------/
       | Yes                  | No
       v                      v
+----------------+   +--------------------+
| Append tuple   |   | Append tuple with  |
| to eligible    |   | reasons to         |
| list           |   | ineligible list    |
+----------------+   +--------------------+
       |                      |
       +----------+-----------+
                  |
                  v
+-----------------------------------+
| Sort eligible_list via Bubble     |
| Sort using 5-level Tie-Break Rule |
+-----------------------------------+
                  |
                  v
+-----------------------------------+
| Assign AWARDED (Rank <= seats)    |
| or WAITLISTED (Rank > seats)      |
+-----------------------------------+
                  |
                  v
+-----------------------------------+
| Print Ranked Table, ASCII Chart,  |
| Ineligible List & Summary         |
+-----------------------------------+
                  |
                  v
+-----------------------------------+
|                END                |
+-----------------------------------+
```

---

## 6. Pseudocode
```text
BEGIN
    INPUT total_seats, num_applicants
    SET subjects = ("Mathematics", "Physics", "Computer Sci", "English", "Chemistry")
    SET eligible_list = []
    SET ineligible_list = []

    FOR idx = 0 TO num_applicants - 1 DO
        INPUT name, roll
        SET total_marks = 0, min_mark = 100, marks = []
        FOR EACH subj IN subjects DO
            INPUT m (validated 0..100)
            APPEND m TO marks
            total_marks = total_marks + m
            IF m < min_mark THEN min_mark = m
        END FOR
        aggregate = total_marks / 5
        INPUT attendance (0..100), income (>= 0)

        SET reasons = []
        IF aggregate < 75.0 THEN APPEND "Agg<75%" TO reasons
        IF min_mark < 60.0 THEN APPEND "SubMin<60" TO reasons
        IF attendance < 80.0 THEN APPEND "Att<80%" TO reasons
        IF income > 500000.0 THEN APPEND "Inc>5L" TO reasons

        IF LENGTH(reasons) == 0 THEN
            APPEND (aggregate, income, attendance, min_mark, name, roll, marks) TO eligible_list
        ELSE
            JOIN reasons INTO reason_str
            APPEND (name, roll, aggregate, min_mark, attendance, income, reason_str) TO ineligible_list
        END IF
    END FOR

    FOR i = 0 TO LENGTH(eligible_list) - 1 DO
        FOR j = 0 TO LENGTH(eligible_list) - i - 2 DO
            UNPACK eligible_list[j] AND eligible_list[j+1]
            IF item j+1 beats item j under tie-break order THEN
                SWAP eligible_list[j] AND eligible_list[j+1]
            END IF
        END FOR
    END FOR

    FOR rank_idx = 0 TO LENGTH(eligible_list) - 1 DO
        rank = rank_idx + 1
        IF rank <= total_seats THEN
            IF aggregate >= 90 AND income <= 250000 THEN status = "AWARDED (100% Waiver)"
            ELSE status = "AWARDED (50% Waiver)"
        ELSE
            status = "WAITLISTED"
        END IF
        PRINT rank, roll, name, aggregate, min_mark, attendance, income, status
    END FOR

    PRINT ASCII bar chart, ineligible_list, and summary counts
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

- Uses **only** variables, arithmetic/comparison/logical operators, `if/elif/else`, `for`/`while` loops, string formatting & pattern multiplication, lists, tuples, and tuple unpacking.
- Implements manual Bubble Sort (`eligible_list[j], eligible_list[j + 1] = eligible_list[j + 1], eligible_list[j]`) with 5-level tie resolution.

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Tie-breaking on identical 90% aggregate + one subject-min failure | Seats: `2`, Applicants: `4`; Ananya (`90%`, `200k`, `95%`), Rohan (`90%`, `350k`, `91%`), Meera (`85%`, `180k`, `88%`), Kabir (`84%`, min `55`, `150k`) | Rank 1: Ananya (`100% Waiver`), Rank 2: Rohan (`50% Waiver`), Rank 3: Meera (`WAITLISTED`), Ineligible: Kabir (`SubMin<60`) | Rank 1: Ananya (`AWARDED 100%`), Rank 2: Rohan (`AWARDED 50%`), Rank 3: Meera (`WAITLISTED`), Kabir (`SubMin<60`) | **PASS** |
| **TC-02** | Multi-level tie break on attendance + multiple ineligible reasons | Seats: `3`, Applicants: `4`; Diya (`85%`, `220k`, `92%`), Arjun (`85%`, `220k`, `96%`), Sneha (`84%`, `74%` att), Vikram (`82%`, `650k` inc) | Rank 1: Arjun (`96%` beats `92%`), Rank 2: Diya, Given: `2/3`; Ineligible: Sneha (`Att<80%`), Vikram (`Inc>5L`) | Rank 1: Arjun (`AWARDED 50%`), Rank 2: Diya (`AWARDED 50%`), Given: `2 / 3`; Sneha (`Att<80%`), Vikram (`Inc>5L`) | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Tie-Breaking & Eligibility Mix
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Multiple Tie-Breakers & Ineligible Reasons
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The University Scholarship Allocation system successfully automates multi-criteria applicant screening, deterministic tie-breaking, seat allocation, and visual score reporting using strictly introductory Python constructs. By leveraging tuples for immutable applicant records and tuple unpacking inside a nested-loop Bubble Sort, the solution maintains clear algorithmic transparency and produces accurate, auditable allocation results.
