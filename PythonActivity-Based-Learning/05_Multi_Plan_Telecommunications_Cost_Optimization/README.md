# Problem 05: Multi-Plan Telecommunications Cost Optimization

## 1. Problem Statement
Design a Multi-Plan Telecommunications Cost Optimization system that evaluates a predefined catalogue of mobile plans against a subscriber's required validity period, estimated data/voice/SMS usage, and maximum budget constraint. The system must calculate excess overage charges for each plan, classify plans as eligible or rejected with clear reasons, rank eligible plans to recommend the most economical option, and display a comparative cost visualization.

---

## 2. Objectives
- Represent a structured plan catalogue using a list of 9-element tuples and unpack plan attributes cleanly in loops.
- Compute excess usage charges independently for data (GB), voice calls (minutes), and SMS.
- Enforce simultaneous validity (`plan_validity >= req_validity`) and budget (`total_cost <= max_budget`) constraints.
- Manually sort eligible plans by total effective cost (with tie-breaking on included data and validity) and compute savings against costlier eligible options.
- Generate an ASCII cost-comparison bar chart distinguishing eligible (`*`) from ineligible (`x`) plans.

---

## 3. Assumptions
1. Five telecom plans are predefined in `plans_catalogue`:
   - `Basic Lite`: `Rs. 249` | `28d` | `15 GB` | `300 min` | `100 SMS` (`Ex: 20/GB, 1.00/min, 1.00/SMS`)
   - `Smart Saver`: `Rs. 399` | `28d` | `42 GB` | `1000 min` | `300 SMS` (`Ex: 15/GB, 0.75/min, 0.50/SMS`)
   - `Data Max 56`: `Rs. 699` | `56d` | `112 GB` | `2500 min` | `1000 SMS` (`Ex: 10/GB, 0.50/min, 0.25/SMS`)
   - `Value Quarterly`: `Rs. 999` | `84d` | `168 GB` | `4000 min` | `2000 SMS` (`Ex: 10/GB, 0.50/min, 0.25/SMS`)
   - `Unlimited Pro`: `Rs. 1499` | `84d` | `300 GB` | `9999 min` | `5000 SMS` (`Ex: 5/GB, 0.25/min, 0.10/SMS`)
2. Excess usage applies only when subscriber usage exceeds the plan's included allowance.
3. If no plan satisfies both constraints, the system reports infeasibility and highlights the lowest-cost plan across the entire catalogue as a fallback reference.

---

## 4. Algorithm
1. **Start** and display the `plans_catalogue` table.
2. Input and validate `user_name`, `req_validity`, `used_data`, `used_calls`, `used_sms`, and `max_budget`.
3. Initialize `evaluated_plans = []`, `eligible_plans = []`, `max_total_cost = 0`.
4. **Loop** through each plan tuple in `plans_catalogue`:
   - Unpack plan parameters.
   - Compute `ex_data`, `ex_calls`, `ex_sms` (`max(0, used - included)`).
   - Compute `excess_charge` and `total_cost = base + excess_charge`.
   - Evaluate eligibility against `req_validity` and `max_budget`; assign rejection reason if failed.
   - Store result tuple in `evaluated_plans` (and `eligible_plans` if eligible).
5. **Sort** `eligible_plans` ascending by `total_cost` using Bubble Sort (tie-break: higher `inc_data`, then longer `validity`).
6. Print the Plan Evaluation Report table and the `*`/`x` ASCII Cost Comparison Bar Chart.
7. If `eligible_plans` is non-empty, recommend `eligible_plans[0]` and display remaining budget and savings; otherwise display the lowest-cost fallback option.
8. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Display Plan Catalogue & Input Subscriber Profile/]
    B --> C{More plans in catalogue?}
    C -- Yes --> D[Unpack plan tuple & compute excess data, calls, SMS]
    D --> E[total_cost = base + excess_charge]
    E --> F{Validity >= Req AND Total <= Budget?}
    F -- Yes --> G[Status = ELIGIBLE; add to eligible_plans]
    F -- No --> H[Assign REJECTED reason]
    G --> C
    H --> C
    C -- No --> I[Bubble Sort eligible_plans by Total Cost]
    I --> J[/Print Evaluation Table & Bar Chart/]
    J --> K{Any Eligible Plan?}
    K -- Yes --> L[/Recommend Cheapest Eligible Plan & Savings/]
    K -- No --> M[/Report No Match & Show Lowest-Cost Fallback/]
    L --> N([End])
    M --> N
```

### ASCII Flowchart
```text
+---------------------------------------+
|                 START                 |
+---------------------------------------+
                    |
                    v
+---------------------------------------+
| Display Telecom Plan Catalogue        |
| Input Validity, Data, Calls, SMS,     |
| and Maximum Budget                    |
+---------------------------------------+
                    |
                    v
      /---------------------------\
      | For each plan in catalogue|
      \---------------------------/
                    |
                    v
+---------------------------------------+
| Compute excess data, calls, SMS       |
| total_cost = base + excess_charge     |
| Check Validity >= Req & Cost <= Budget|
| Append to evaluated / eligible lists  |
+---------------------------------------+
                    |
                    v
+---------------------------------------+
| Sort eligible_plans by Total Cost     |
| Print Evaluation Table & Bar Chart    |
+---------------------------------------+
                    |
                    v
        /-----------------------\
       / Any Eligible Plan Found \
       \-------------------------/
           | Yes            | No
           v                v
+------------------+  +------------------+
| Recommend Best   |  | Show No-Match &  |
| Plan + Savings   |  | Cheapest Fallback|
+------------------+  +------------------+
           |                |
           +-------+--------+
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
    DEFINE plans_catalogue AS list of plan tuples
    INPUT user_name, req_validity, used_data, used_calls, used_sms, max_budget
    SET evaluated_plans = [], eligible_plans = [], max_total_cost = 0

    FOR EACH plan IN plans_catalogue DO
        UNPACK plan
        ex_data = MAX(0, used_data - inc_data)
        ex_calls = MAX(0, used_calls - inc_calls)
        ex_sms = MAX(0, used_sms - inc_sms)
        excess_charge = ex_data * ex_d_rate + ex_calls * ex_c_rate + ex_sms * ex_s_rate
        total_cost = base + excess_charge

        IF val < req_validity AND total_cost > max_budget THEN status = "REJECTED (Validity & Budget)"
        ELSE IF val < req_validity THEN status = "REJECTED (Low Validity)"
        ELSE IF total_cost > max_budget THEN status = "REJECTED (Over Budget)"
        ELSE status = "ELIGIBLE"

        APPEND evaluation tuple TO evaluated_plans
        IF status == "ELIGIBLE" THEN APPEND TO eligible_plans
    END FOR

    SORT eligible_plans ascending by total_cost (tie-break: higher data, longer validity)
    PRINT evaluation table and ASCII bar chart ('*' eligible, 'x' ineligible)
    IF LENGTH(eligible_plans) > 0 THEN
        PRINT recommended plan = eligible_plans[0], remaining budget, savings
    ELSE
        FIND minimum total_cost plan in evaluated_plans as fallback
    END IF
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Heavy data user with 50-day validity & `Rs. 1200` budget | `Aditya Varma`, Validity `50`, Data `140 GB`, Calls `1800`, SMS `400`, Budget `1200` | Eligible: `Data Max 56` (`699 + 280 = 979.00`) & `Value Quarterly` (`999.00`); Best: `Data Max 56` saving `Rs. 20.00` | Recommended: `Data Max 56` at `Rs. 979.00` (`Base 699 + Excess 280`), Budget left `Rs. 221.00`, Savings `Rs. 20.00` | **PASS** |
| **TC-02** | Tight budget (`Rs. 850`) with high usage (`80d`, `200 GB`) | `Neha Gupta`, Validity `80`, Data `200 GB`, Calls `3000`, SMS `500`, Budget `850` | All 5 plans rejected; Lowest-Cost Fallback: `Value Quarterly` at `Rs. 1319.00` (`Over Budget`) | `No plan meets both validity and budget constraints`; Fallback: `Value Quarterly` at `Rs. 1319.00` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Heavy Data User Within Budget
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Tight Budget Triggering No Eligible Plan
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Multi-Plan Telecommunications Cost Optimization system effectively compares competing service tiers under multi-dimensional usage, validity, and budget constraints. Using tuple-based catalogues, manual sorting, and visual comparison charts, it accurately identifies the lowest effective total-cost plan as well as clear fallback alternatives when budgets are overly restrictive.
