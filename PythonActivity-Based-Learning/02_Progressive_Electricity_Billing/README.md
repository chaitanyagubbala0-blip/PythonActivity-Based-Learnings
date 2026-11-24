# Problem 02: Progressive Electricity Billing

## 1. Problem Statement
Design a Progressive Electricity Billing and Spike Analysis system that computes monthly household electricity bills using tiered consumption slabs, a fixed meter charge, conditional peak surcharges, and eco/prompt-payment rebates. The system must compare bills across multiple consecutive months, compute consumption and billing averages, visualize monthly spending, and automatically flag unusual month-over-month or above-average increases.

---

## 2. Objectives
- Model progressive utility slab calculations cleanly using conditional branching (`if/elif/else` / sequential slab reduction).
- Track multi-month billing records using tuples stored in a list and process them via tuple unpacking.
- Implement anomaly/spike detection comparing each month against both the prior month (`> 25%` increase) and the multi-month average (`> 30%` above average).
- Generate an aligned billing ledger and a scaled ASCII bar chart using string multiplication.

---

## 3. Assumptions
1. Progressive domestic energy tariff slabs (per month):
   - `0 – 100` units: `Rs. 3.00 / unit`
   - `101 – 200` units: `Rs. 4.50 / unit`
   - `201 – 400` units: `Rs. 6.50 / unit`
   - `Above 400` units: `Rs. 8.00 / unit`
2. Fixed meter charge: `Rs. 120.00 / month`.
3. Surcharge: `10%` of the energy charge applied if consumption exceeds `300` units.
4. Rebates (applied cumulatively on `energy_charge + fixed_charge + surcharge`):
   - `5%` Eco-Rebate if monthly consumption `<= 150` units.
   - `2%` Prompt-Payment Rebate if paid early (`Y`).
5. At least `2` months are analyzed per run.
6. A month is flagged as an unusual increase (`SPIKE` / `HIGH`) if its net bill increases by `> 25%` over the previous month OR exceeds the multi-month average bill by `> 30%`.

---

## 4. Algorithm
1. **Start** and display the tariff slabs, surcharge, and rebate rules.
2. Input `consumer_name`, `meter_no`, and `num_months` (`>= 2`).
3. Initialize `monthly_records = []`, `total_units_all = 0`, `total_bill_all = 0`, `max_bill = 0`.
4. **Loop** `i` from `0` to `num_months - 1`:
   - Input `month_name`, `units` (`>= 0`), and `early_pay` (`Y`/`N`).
   - Compute `energy_charge` progressively across slabs (`>400`, `201-400`, `101-200`, `0-100`).
   - Set `fixed_charge = 120.00`.
   - If `units > 300`, compute `surcharge = energy_charge * 0.10`, else `0.0`.
   - Compute `subtotal = energy_charge + fixed_charge + surcharge`.
   - Determine `rebate_rate` (`+0.05` if `units <= 150`, `+0.02` if `early_pay == "Y"`).
   - Compute `rebate = subtotal * rebate_rate` and `net_bill = subtotal - rebate`.
   - Append `(month_name, units, energy_charge, fixed_charge, surcharge, rebate, net_bill)` to `monthly_records`.
   - Update cumulative totals and `max_bill`.
5. Compute `avg_units` and `avg_bill`.
6. **Loop** through `monthly_records`:
   - Unpack tuple fields.
   - For `idx > 0`, compute `mom_increase` vs previous month and `avg_excess` vs `avg_bill`.
   - Flag `SPIKE` if `mom_increase > 25%` or `avg_excess > 30%` (and record in `spike_months`).
   - Print formatted ledger row.
7. Generate horizontal ASCII bar chart scaled to `max_bill` (max width `40` `#` characters).
8. Print consumption/billing averages and spike alert summary, then **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input consumer_name, meter_no, num_months >= 2/]
    B --> C{More months?}
    C -- Yes --> D[/Input month_name, units, early_pay/]
    D --> E[Compute Progressive Slab Energy Charge]
    E --> F[Add Fixed Rs.120 & 10% Surcharge if units > 300]
    F --> G[Apply 5% Eco Rebate if units <= 150 & 2% Early-Pay Rebate]
    G --> H[Store tuple in monthly_records & update totals]
    H --> C
    C -- No --> I[Compute avg_units and avg_bill]
    I --> J[Compare each month vs previous month & average]
    J --> K{MoM > 25% or Avg Excess > 30%?}
    K -- Yes --> L[Flag SPIKE & add to spike_months]
    K -- No --> M[Mark Normal]
    L --> N[/Print Ledger, ASCII Bar Chart & Spike Summary/]
    M --> N
    N --> O([End])
```

### ASCII Flowchart
```text
+--------------------------------------+
|                START                 |
+--------------------------------------+
                   |
                   v
+--------------------------------------+
| INPUT consumer_name, meter_no,       |
| num_months (>= 2)                    |
+--------------------------------------+
                   |
                   v
      /--------------------------\
      | For each month 1..M      |
      \--------------------------/
                   |
                   v
+--------------------------------------+
| Input month_name, units, early_pay   |
| Calculate slab-wise energy_charge    |
| Add fixed (120) & surcharge (>300 u) |
| Subtract eco (<=150 u) & early rebate|
| Append tuple to monthly_records      |
+--------------------------------------+
                   |
                   v
+--------------------------------------+
| Compute avg_units & avg_bill         |
+--------------------------------------+
                   |
                   v
      /--------------------------\
      | Check MoM >25% / Avg>30% |
      \--------------------------/
         | Yes               | No
         v                   v
+-----------------+  +-----------------+
| Flag SPIKE      |  | Status = Normal |
+-----------------+  +-----------------+
         |                   |
         +---------+---------+
                   |
                   v
+--------------------------------------+
| Print Ledger, ASCII Bar Chart,       |
| Totals, Averages & Spike Alerts      |
+--------------------------------------+
                   |
                   v
+--------------------------------------+
|                 END                  |
+--------------------------------------+
```

---

## 6. Pseudocode
```text
BEGIN
    INPUT consumer_name, meter_no, num_months (>= 2)
    SET monthly_records = [], total_units = 0, total_bill = 0, max_bill = 0

    FOR i = 0 TO num_months - 1 DO
        INPUT month_name, units (>= 0), early_pay (Y/N)
        rem = units
        energy_charge = 0
        IF rem > 400 THEN energy_charge += (rem - 400) * 8.00; rem = 400
        IF rem > 200 THEN energy_charge += (rem - 200) * 6.50; rem = 200
        IF rem > 100 THEN energy_charge += (rem - 100) * 4.50; rem = 100
        energy_charge += rem * 3.00

        fixed_charge = 120.00
        surcharge = (energy_charge * 0.10) IF units > 300 ELSE 0.0
        subtotal = energy_charge + fixed_charge + surcharge

        rebate_rate = 0.0
        IF units <= 150 THEN rebate_rate += 0.05
        IF early_pay == "Y" THEN rebate_rate += 0.02

        rebate = subtotal * rebate_rate
        net_bill = subtotal - rebate
        APPEND (month_name, units, energy_charge, fixed_charge, surcharge, rebate, net_bill) TO monthly_records
        UPDATE total_units, total_bill, max_bill
    END FOR

    avg_bill = total_bill / num_months
    FOR idx = 0 TO num_months - 1 DO
        UNPACK monthly_records[idx]
        IF idx > 0 AND (MoM_increase > 25% OR avg_excess > 30%) THEN
            FLAG "SPIKE"
        END IF
        PRINT ledger row
    END FOR

    PRINT ASCII bar chart scaled by max_bill AND analytics summary
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | 4-month domestic billing with summer consumption spikes | `Ramesh Kulkarni`, `4` months: `Jan` (`120`, `Y`), `Feb` (`140`, `Y`), `Mar` (`260`, `N`), `Apr` (`460`, `N`) | Net bills: `474.30`, `558.00`, `1260.00` (`SPIKE +125.8%`), `2903.00` (`SPIKE +130.4%`); Total `Rs. 5195.30`, `2` spikes | Bills `474.30`, `558.00`, `1260.00` (`SPIKE +125.8%`), `2903.00` (`SPIKE +130.4%`); Total `Rs. 5195.30`, `2` spikes | **PASS** |
| **TC-02** | Consistent low-usage household qualifying for eco-rebate | `Lakshmi Devi`, `3` months: `Aug` (`95`, `Y`), `Sep` (`110`, `Y`), `Oct` (`130`, `N`) | Net bills: `376.65`, `432.45`, `527.25`; Total `Rs. 1336.35`, Avg `445.45/mo`, `0` spikes | Bills `376.65`, `432.45`, `527.25`; Total `Rs. 1336.35`, Avg `445.45/mo`, `0` unusual increases | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: 4-Month Domestic Usage with Summer Spike
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Consistent Low-Usage Eco-Rebate Household
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Progressive Electricity Billing system accurately models multi-slab energy tariffs, fixed meter charges, high-usage surcharges, and layered rebates while providing automated anomaly detection across billing cycles. Using tuples, lists, conditionals, loops, and ASCII chart generation, it gives households clear visibility into both itemized charges and abnormal consumption jumps.
