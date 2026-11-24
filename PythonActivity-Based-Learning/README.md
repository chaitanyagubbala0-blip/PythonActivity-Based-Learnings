# Python Activity-Based Learning (`PythonActivity-Based-Learning`)

Complete Python Activity-Based Learning portfolio containing **10 real-world problem solutions** implemented strictly within the assigned introductory Python syllabus. Every problem folder includes a full academic report (`README.md`), standalone executable Python source code (`solution.py`), and verified terminal execution screenshots (`screenshots/`).

---

## Assigned Syllabus Scope

All 10 Python programs are strictly verified (via AST audit) to use **only** the following syllabus topics:
- Computational Thinking, Algorithms, Flowcharts, and Pseudocode
- Variables, Data Types (`int`, `float`, `str`, `bool`), and Operators
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`for`, `while`, `range()`, nested loops, input validation loops)
- Strings and Pattern Generation (formatted tables, boxed invoices, ASCII bar charts)
- Lists and Nested Lists
- Tuples, Tuple Operations, and Tuple Unpacking

> **Strict Compliance Note:** No user-defined functions (`def`), dictionaries (`dict`), sets (`set`), classes, external module imports (`import`), list comprehensions, `lambda`, or `try/except` blocks are used anywhere in the source code.

---

## Repository Index

| # | Problem Title | Key Concepts Demonstrated | Folder & Deliverables |
| :-: | :--- | :--- | :--- |
| 01 | **University Scholarship Allocation** | Multi-criteria conditionals, manual Bubble Sort with 5-level tie-breaking, tuple unpacking, `#` score bar chart | [`01_University_Scholarship_Allocation/`](01_University_Scholarship_Allocation/README.md) |
| 02 | **Progressive Electricity Billing** | Progressive tariff slabs, surcharges, cumulative rebates, MoM/average spike detection, ASCII bill chart | [`02_Progressive_Electricity_Billing/`](02_Progressive_Electricity_Billing/README.md) |
| 03 | **Hospital Billing and Patient Classification** | `while` constraint validation, conditional concessions with 40% cap, policy classification, 78-col boxed invoices | [`03_Hospital_Billing_and_Patient_Classification/`](03_Hospital_Billing_and_Patient_Classification/README.md) |
| 04 | **Employee Payroll and Deduction Analysis** | Allowances, overtime, rating incentives, progressive income tax slabs, two-column boxed payslips & ratio bars | [`04_Employee_Payroll_and_Deduction_Analysis/`](04_Employee_Payroll_and_Deduction_Analysis/README.md) |
| 05 | **Multi-Plan Telecommunications Cost Optimization** | Tuple catalogue, excess usage calculation, validity & budget filtering, manual cost sort, `*`/`x` comparison chart | [`05_Multi_Plan_Telecommunications_Cost_Optimization/`](05_Multi_Plan_Telecommunications_Cost_Optimization/README.md) |
| 06 | **Railway Fare and Reservation Calculator** | Distance slabs, class tuple lookup, age/gender concessions, time-tiered cancellation penalties, reservation slip | [`06_Railway_Fare_and_Reservation_Calculator/`](06_Railway_Fare_and_Reservation_Calculator/README.md) |
| 07 | **Retail Billing with Multiple Discount Rules** | Nested category tax accumulators, bulk + threshold + loyalty discounts, `min(3000, 20%)` cap, proportional GST | [`07_Retail_Billing_with_Multiple_Discount_Rules/`](07_Retail_Billing_with_Multiple_Discount_Rules/README.md) |
| 08 | **Manufacturing Cost and Profitability Analysis** | Material/wastage/labour/machine/overhead costing, break-even & target pricing, cost-share ASCII bars | [`08_Manufacturing_Cost_and_Profitability_Analysis/`](08_Manufacturing_Cost_and_Profitability_Analysis/README.md) |
| 09 | **Multi-Currency Travel Budget Analysis** | Exchange rate tuple lookup, conditional forex fees, nested-list category totals, largest category tie detection | [`09_Multi_Currency_Travel_Budget_Analysis/`](09_Multi_Currency_Travel_Budget_Analysis/README.md) |
| 10 | **Campus Event Financial Planning** | Fixed vs variable costing, sponsor tuples, integer ceiling break-even analysis, 5-scenario sensitivity table | [`10_Campus_Event_Financial_Planning/`](10_Campus_Event_Financial_Planning/README.md) |

---

## Standard Structure of Each Problem Folder

Each problem directory follows a uniform academic structure:
```text
XX_Problem_Name/
├── README.md                  # Problem statement, objectives, assumptions, algorithm,
│                              # Mermaid & ASCII flowcharts, pseudocode, test cases, conclusion
├── solution.py                # Standalone syllabus-compliant Python 3 solution
└── screenshots/
    ├── test_case_1.png        # Terminal capture of Test Case 1 execution
    └── test_case_2.png        # Terminal capture of Test Case 2 execution
```

---

## How to Run Any Solution

Requires **Python 3.x** (no external packages needed):

```bash
cd 01_University_Scholarship_Allocation
python3 solution.py
```

---

## Pushing to Your GitHub Repository

This local repository is pre-initialized and committed on the `main` branch. To upload it to your GitHub account (`PythonActivity-Based-Learning`):

```bash
git remote add origin https://github.com/<your-username>/PythonActivity-Based-Learning.git
git branch -M main
git push -u origin main
```
