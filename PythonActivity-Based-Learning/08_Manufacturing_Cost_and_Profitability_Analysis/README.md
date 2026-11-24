# Problem 08: Manufacturing Cost and Profitability Analysis

## 1. Problem Statement
Develop a Manufacturing Cost and Profitability Analysis system that evaluates multiple production batches by calculating raw material cost, material wastage cost, direct labour charges, machine running costs, and fixed overheads. The system must derive unit break-even cost, total revenue, net profit/loss, and actual profit margin, compare actual margin against a specified target profit margin (`TARGET MET`, `BELOW TARGET`, or `LOSS`), compute the required selling price to achieve the target, and visualize cost share breakdowns.

---

## 2. Objectives
- Decompose manufacturing cost accounting into material, wastage, labour, machine, and overhead components.
- Calculate break-even unit cost, target-margin selling price, net profit/loss, and plant-wide margin.
- Store batch analytics as tuples and unpack them to render detailed batch cost sheets and an overall plant scorecard.
- Generate horizontal ASCII percentage bars highlighting each cost driver's share of total production cost.

---

## 3. Assumptions
1. **Cost Formulae**:
   - `Base Material Cost = material_qty * material_rate`
   - `Wastage Cost = Base Material Cost * (wastage_pct / 100)` (`0 <= wastage_pct < 100`)
   - `Labour Cost = labour_hours * labour_rate`
   - `Machine Cost = machine_hours * machine_rate`
   - `Total Cost = Base Material + Wastage + Labour + Machine + Fixed Overhead`
   - `Unit Cost (Break-Even Price) = Total Cost / units_produced`
2. **Profitability Formulae**:
   - `Total Revenue = units_produced * proposed_selling_price`
   - `Net Profit = Total Revenue - Total Cost`
   - `Actual Profit Margin % (on Cost) = (Net Profit / Total Cost) * 100`
   - `Required Selling Price = Unit Cost * (1 + Target Margin % / 100)`
3. **Verdict Policy**:
   - `TARGET MET`: `actual_margin >= target_margin`
   - `BELOW TARGET`: `0 <= net_profit` and `actual_margin < target_margin`
   - `LOSS`: `net_profit < 0`.

---

## 4. Algorithm
1. **Start** and input `num_batches` (`> 0`).
2. Initialize `batch_records = []`, `total_plant_cost = 0`, `total_plant_revenue = 0`, `targets_met = 0`.
3. **Loop** `i` from `0` to `num_batches - 1`:
   - Input and validate `prod_name`, `units`, `mat_qty`, `mat_rate`, `wastage_pct`, `lab_hrs`, `lab_rate`, `mach_hrs`, `mach_rate`, `overhead`, `target_margin`, and `sell_price`.
   - Compute all cost heads, `total_cost`, `unit_cost`, `total_revenue`, `net_profit`, `actual_margin`, and `required_price`.
   - Assign `status` (`TARGET MET` / `BELOW TARGET` / `LOSS`); increment `targets_met` if target met.
   - Store batch tuple in `batch_records` and accumulate plant totals.
4. **Loop** through `batch_records` to print each batch's Cost Sheet and Cost Share Breakdown ASCII bar chart.
5. Compute overall `plant_profit` and `plant_margin`, and print the Overall Plant Profitability Scorecard.
6. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input num_batches/]
    B --> C{More batches?}
    C -- Yes --> D[/Input units, material, wastage%, labour, machine, overhead, target%, price/]
    D --> E[Compute Total Cost, Unit Cost, Revenue, Net Profit, Actual Margin%]
    E --> F{Margin >= Target?}
    F -- Yes --> G[Verdict = TARGET MET; targets_met++]
    F -- No --> H{Net Profit >= 0?}
    H -- Yes --> I[Verdict = BELOW TARGET]
    H -- No --> J[Verdict = LOSS]
    G --> K[Append batch tuple to batch_records]
    I --> K
    J --> K
    K --> C
    C -- No --> L[/Print Batch Cost Sheets, Share Bars & Plant Scorecard/]
    L --> M([End])
```

### ASCII Flowchart
```text
+----------------------------------------+
|                 START                  |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| INPUT num_batches (> 0)                |
+----------------------------------------+
                    |
                    v
      /---------------------------\
      | For each batch 1..N       |
      \---------------------------/
                    |
                    v
+----------------------------------------+
| Input units, material, wastage%,       |
| labour, machine, overhead, target%,    |
| proposed selling price                 |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Compute Total Cost, Unit Cost, Revenue,|
| Net Profit, Actual Margin & Req Price  |
+----------------------------------------+
                    |
                    v
     /----------------------------\
    / Actual Margin >= Target?     \
    \------------------------------/
      | Yes                   | No
      v                       v
+------------+     /-------------------\
| TARGET MET |    / Net Profit >= 0?    \
+------------+    \---------------------/
      |             | Yes            | No
      |             v                v
      |      +--------------+   +--------+
      |      | BELOW TARGET |   |  LOSS  |
      |      +--------------+   +--------+
      |             |                |
      +-------------+----------------+
                    |
                    v
+----------------------------------------+
| Print Batch Cost Sheets, Cost Share    |
| Breakdown Bars & Plant Scorecard       |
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
    INPUT num_batches (> 0)
    SET batch_records = [], total_plant_cost = 0, total_plant_revenue = 0, targets_met = 0

    FOR i = 0 TO num_batches - 1 DO
        INPUT prod_name, units, mat_qty, mat_rate, wastage_pct, lab_hrs, lab_rate, mach_hrs, mach_rate, overhead, target_margin, sell_price
        base_mat = mat_qty * mat_rate
        wastage = base_mat * (wastage_pct / 100)
        total_cost = base_mat + wastage + (lab_hrs * lab_rate) + (mach_hrs * mach_rate) + overhead
        unit_cost = total_cost / units
        total_revenue = units * sell_price
        net_profit = total_revenue - total_cost
        actual_margin = (net_profit / total_cost) * 100
        required_price = unit_cost * (1 + target_margin / 100)

        IF actual_margin >= target_margin THEN status = "TARGET MET"; targets_met += 1
        ELSE IF net_profit >= 0 THEN status = "BELOW TARGET"
        ELSE status = "LOSS"

        APPEND batch tuple TO batch_records
        UPDATE total_plant_cost, total_plant_revenue
    END FOR

    PRINT individual batch cost sheets with cost-share ASCII bars
    PRINT overall plant profitability scorecard
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Two batches: one exceeding target (`50.23%` vs `25%`), one profitable but below target (`7.53%` vs `20%`) | `Steel Bracket X1` (`500u`, price `195`, target `25%`); `Copper Valve V2` (`200u`, price `440`, target `20%`) | Bracket: Cost `64900`, Profit `32600` (`50.23%` `TARGET MET`); Valve: Cost `81840`, Profit `6160` (`7.53%` `BELOW TARGET`, Req `491.04`); Plant Net `38760` | Bracket `TARGET MET` (`50.23%`); Valve `BELOW TARGET` (`7.53%`, Req `Rs. 491.04`); Plant Net `38760.00` (`26.41%`) | **PASS** |
| **TC-02** | Loss-making production batch where selling price `<` unit cost | `Plastic Casing P9` (`1000u`, mat `300x90`, wast `10%`, lab `50x150`, mach `30x250`, ovh `8000`, target `15%`, price `48`) | Total Cost `52700` (Unit `52.70`), Revenue `48000`, Loss `-4700.00` (`-8.92%` `LOSS`), Req Price `60.60` | Unit Cost `52.70` vs `48.00`, Loss `Rs. -4700.00` (`-8.92%`, `LOSS`), Req Price `Rs. 60.60` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Target Met vs Below Target Batches
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Loss-Making Batch Alert
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Manufacturing Cost and Profitability Analysis system equips production planners with granular cost-driver visibility, exact break-even and target pricing guidance, and automated profitability alerts—all built strictly within introductory Python fundamentals.
