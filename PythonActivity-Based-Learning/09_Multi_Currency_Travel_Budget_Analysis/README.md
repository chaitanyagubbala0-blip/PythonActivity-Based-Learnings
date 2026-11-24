# Problem 09: Multi-Currency Travel Budget Analysis

## 1. Problem Statement
Create a Multi-Currency Travel Budget Analysis system that converts international and domestic travel expenses into a home currency (`INR`) using supplied exchange rates, incorporates percentage-based forex conversion fees on foreign-currency entries, aggregates expenditures across standard travel categories, compares total planned spending against the traveler's budget, and identifies both the largest spending category (handling ties) and the highest single expense item.

---

## 2. Objectives
- Store supplied exchange rate tables as a list of tuples (`(code, name, rate)`) and category names as a tuple.
- Track category-wise spending totals using a nested list `[[category, total], ...]` without dictionaries.
- Incorporate conditional forex conversion fees (`0%` for `INR`, `conv_fee_pct%` for foreign currencies).
- Compare planned spending vs budget (`UNDER BUDGET`, `OVER BUDGET`, or `EXACTLY ON BUDGET`) and detect largest expense categories with tie support.
- Render an aligned expense ledger and a category-wise ASCII spending bar chart.

---

## 3. Assumptions
1. **Supplied Exchange Rates to INR**:
   - `INR = 1.00`, `USD = 84.50`, `EUR = 91.20`, `GBP = 106.80`, `AED = 23.00`, `JPY = 0.56`, `SGD = 63.10`.
2. **Supported Expense Categories**:
   - `FLIGHTS`, `ACCOMMODATION`, `FOOD`, `TRANSPORT`, `ACTIVITIES`, `SHOPPING`.
3. **Forex Conversion Fee Policy**:
   - Applied at `conv_fee_pct%` (`0–25%`) on the converted INR base value for all non-`INR` transactions; `0%` for `INR`.
4. All expense entries belong to one of the 6 supported categories and 7 supported currencies (validated via `while` loops).

---

## 4. Algorithm
1. **Start** and display supplied exchange rates and expense categories.
2. Input and validate `traveler`, `trip_dest`, `budget_inr` (`> 0`), `conv_fee_pct` (`0..25`), and `num_exp` (`> 0`).
3. Initialize `cat_totals` nested list with `[cat, 0.0]` for each category, plus `expense_records = []`.
4. **Loop** `i` from `0` to `num_exp - 1`:
   - Input `desc`, valid `cat_in`, valid `curr_in` (finding `matched_rate` from `exchange_rates`), and `foreign_amt` (`>= 0`).
   - Compute `base_inr = foreign_amt * matched_rate`.
   - Compute `fee_inr = 0` if `curr_in == "INR"` else `base_inr * (conv_fee_pct / 100)`.
   - Compute `total_inr = base_inr + fee_inr` and update `cat_totals` and `expense_records`.
5. Scan `cat_totals` to find `max_cat_amt` and `largest_cats` (handling ties).
6. Scan `expense_records` to identify `costliest_item`.
7. Print the Travel Expense Ledger table and Category-Wise Spending Bar Chart.
8. Compute budget variance (`budget_inr - total_spent_inr`) and display the Budget Variance & Analytics Summary.
9. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input traveler, dest, budget_inr, conv_fee_pct, num_exp/]
    B --> C[Initialize cat_totals nested list & expense_records]
    C --> D{More expense entries?}
    D -- Yes --> E[/Input desc, category, currency, foreign_amt/]
    E --> F[Look up rate; base_inr = foreign_amt * rate]
    F --> G{Currency == INR?}
    G -- Yes --> H[fee_inr = 0]
    G -- No --> I[fee_inr = base_inr * conv_fee_pct / 100]
    H --> J[total_inr = base_inr + fee_inr; update cat_totals & records]
    I --> J
    J --> D
    D -- No --> K[Find largest expense category & costliest item]
    K --> L[Compare total_spent_inr vs budget_inr]
    L --> M[/Print Ledger, Category Bar Chart & Variance Summary/]
    M --> N([End])
```

### ASCII Flowchart
```text
+----------------------------------------+
|                 START                  |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Input traveler, dest, budget_inr,      |
| conv_fee_pct, num_exp                  |
+----------------------------------------+
                    |
                    v
      /---------------------------\
      | For each expense 1..N     |
      \---------------------------/
                    |
                    v
+----------------------------------------+
| Input desc, category, currency, amount |
| base_inr = amount * exchange_rate      |
| fee_inr = 0 if INR else base * fee%    |
| total_inr = base_inr + fee_inr         |
| Update cat_totals & expense_records    |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Scan cat_totals for largest category   |
| Scan expense_records for max item      |
| Compute budget variance (Under / Over) |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Print Expense Ledger, Category Chart,  |
| & Budget Variance Summary              |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
|                  END                   |
+----------------------------------------+
```

---

## 6. Pseudocode
```text
BEGIN
    DEFINE exchange_rates AS list of (code, name, rate) tuples
    DEFINE categories = ("FLIGHTS", "ACCOMMODATION", "FOOD", "TRANSPORT", "ACTIVITIES", "SHOPPING")
    INPUT traveler, trip_dest, budget_inr, conv_fee_pct, num_exp

    INITIALIZE cat_totals = [[cat, 0.0] for each cat]
    SET expense_records = [], total_base = 0, total_fees = 0, total_spent = 0

    FOR i = 0 TO num_exp - 1 DO
        INPUT desc, valid cat_in, valid curr_in, foreign_amt
        FIND matched_rate for curr_in
        base_inr = foreign_amt * matched_rate
        fee_inr = 0 IF curr_in == "INR" ELSE base_inr * (conv_fee_pct / 100)
        total_inr = base_inr + fee_inr
        ADD total_inr TO matching cat_totals entry
        APPEND expense tuple TO expense_records
        UPDATE totals
    END FOR

    FIND largest_cats from cat_totals AND costliest_item from expense_records
    COMPUTE diff = budget_inr - total_spent
    PRINT Expense Ledger, Category Bar Chart, and Budget Variance Summary
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Europe trip (`INR` + `EUR` with `2.5%` forex fee) staying under budget | `Shreya Deshmukh`, Budget `180000`, Fee `2.5%`, `5` items: Flights `INR 54000`, Hotel `EUR 420`, Meals `EUR 160`, Rail `EUR 180`, Museum `EUR 95` | Base `131976.00`, Fees `1949.40`, Total `133925.40`, `UNDER BUDGET by Rs. 46074.60 (25.6%)`, Largest: `FLIGHTS` (`54000`) | Spent `133925.40`, `UNDER BUDGET by Rs. 46074.60 (25.6% saved)`, Largest: `FLIGHTS (Rs. 54000.00)` | **PASS** |
| **TC-02** | Multi-currency Dubai & Singapore trip (`INR`, `AED`, `SGD`, `USD`, `3%` fee) exceeding budget | `Karthikeya S`, Budget `95000`, Fee `3.0%`, `4` items: Airfare `INR 38000`, Hotel `AED 1200`, Cruise `SGD 220`, Gift `USD 300` | Base `104832.00`, Fees `2004.96`, Total `106836.96`, `OVER BUDGET by Rs. 11836.96 (12.5%)`, Largest: `FLIGHTS` (`38000`) | Spent `106836.96`, `OVER BUDGET by Rs. 11836.96 (12.5% excess)`, Largest: `FLIGHTS (Rs. 38000.00)` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Europe Trip Within Budget
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Dubai & Singapore Over-Budget Trip
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Multi-Currency Travel Budget Analysis system converts heterogeneous foreign expenses, accounts for forex markups, tracks category shares via nested lists, and identifies budget variances and dominant spending drivers cleanly using introductory Python constructs.
