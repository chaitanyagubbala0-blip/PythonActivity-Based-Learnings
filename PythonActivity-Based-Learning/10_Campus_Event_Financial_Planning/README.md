# Problem 10: Campus Event Financial Planning

## 1. Problem Statement
Design a Campus Event Financial Planning and Break-Even Analysis system that calculates fixed event expenses (venue rental, equipment & AV setup, transport logistics, and contingency) and per-participant variable costs (catering and certificates/kits). The system must track committed sponsorships, evaluate sponsorship shortfalls against a target goal, compute participant registration revenue, determine the net financial surplus or deficit, calculate the minimum registration count required to break even (including edge cases where break-even is impossible), and generate a multi-scenario sensitivity projection table.

---

## 2. Objectives
- Distinguish fixed costs from variable per-participant costs in event budgeting.
- Track multiple committed sponsors using a list of `(sponsor_name, pledged_amount)` tuples.
- Compute break-even registration count using integer ceiling logic (`//` and conditional increment) without importing the `math` module.
- Handle edge cases cleanly when registration fee `<=` variable cost per participant (`Break-Even IMPOSSIBLE`).
- Generate a 5-point scenario sensitivity table (`50%`, `75%`, `100%`, `125%`, `150%` of expected attendance) with `+`/`-` visual patterns.

---

## 3. Assumptions
1. **Fixed Costs**: Venue Rental, Equipment & AV Setup, Transport & Logistics, and Fixed Contingency.
2. **Variable Costs (per participant)**: Catering Cost + Certificate & Kit Cost.
3. **Revenue Sources**:
   - `Participant Contributions = expected_part * reg_fee`
   - `Total Sponsorship Received = sum of committed sponsor pledges`
   - `Sponsorship Shortfall = max(0, target_spons - total_spons_received)`
4. **Break-Even Logic**:
   - `Uncovered Fixed Cost = max(0, total_fixed_cost - total_spons_received)`
   - `Contribution Margin = reg_fee - (catering_per_head + cert_per_head)`
   - If `uncovered_fixed > 0` and `contrib_margin <= 0` (or `contrib_margin < 0`), break-even via registrations is impossible.
   - Otherwise, `break_even_count = ceil(uncovered_fixed / contrib_margin)` computed using floor division `//` and remainder verification.

---

## 4. Algorithm
1. **Start** and input `event_name`.
2. Input and validate fixed cost heads (`venue_cost`, `equip_cost`, `transport_cost`, `misc_fixed`) and variable cost heads (`catering_per_head`, `cert_per_head`).
3. Input `expected_part`, `reg_fee`, `target_spons`, `num_sponsors`, and each sponsor's `(name, amount)` tuple into `sponsor_list`.
4. Compute `total_fixed_cost`, `var_cost_per_head`, `total_var_cost`, `total_event_cost`, `participant_contrib`, `total_revenue`, `spons_shortfall`, and `net_surplus`.
5. Compute `uncovered_fixed` and `contrib_margin`:
   - Check feasibility; if feasible and `uncovered_fixed > 0`, calculate ceiling `break_even_count` via integer floor division.
6. Print Cost Structure Breakdown, Revenue & Sponsorship Shortfall Analysis, and Break-Even Analysis.
7. **Loop** over `multipliers = (0.50, 0.75, 1.00, 1.25, 1.50)` to print the Scenario Sensitivity Table with `+`/`-` visual indicators.
8. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input Fixed Costs, Variable Costs/Head, Expected Count, Fee & Sponsors/]
    B --> C[Compute Total Fixed, Total Variable, Total Event Cost]
    C --> D[Compute Participant Revenue, Total Sponsorship & Shortfall]
    D --> E[Compute Uncovered Fixed & Unit Contribution Margin]
    E --> F{Margin > 0 or Uncovered==0 with Margin>=0?}
    F -- Yes --> G[Compute Integer Ceiling Break-Even Count]
    F -- No --> H[Mark Break-Even IMPOSSIBLE]
    G --> I[Loop Multipliers 50%..150% for Sensitivity Table]
    H --> I
    I --> J[/Print Financial Plan, Break-Even & Scenario Table/]
    J --> K([End])
```

### ASCII Flowchart
```text
+----------------------------------------+
|                 START                  |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Input Fixed Costs (Venue, Equip,       |
| Transport, Contingency) & Variable     |
| Costs/Head (Catering, Certificates)    |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Input Expected Participants, Fee,      |
| Target Goal & Committed Sponsor Tuples |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Compute Total Cost, Total Revenue,     |
| Sponsorship Shortfall & Net Surplus    |
| Uncovered Fixed & Contribution Margin  |
+----------------------------------------+
                    |
                    v
      /----------------------------\
     / Break-Even Possible?         \
     \------------------------------/
        | Yes                    | No
        v                        v
+------------------+   +--------------------+
| Compute ceiling  |   | Report IMPOSSIBLE  |
| break-even count |   | (Fee <= Var/Head)  |
+------------------+   +--------------------+
        |                        |
        +-----------+------------+
                    |
                    v
+----------------------------------------+
| Loop Scenario Multipliers (50%..150%)  |
| Print Financial Plan & Sensitivity     |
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
    INPUT event_name
    INPUT venue_cost, equip_cost, transport_cost, misc_fixed (>= 0)
    INPUT catering_per_head, cert_per_head (>= 0)
    INPUT expected_part, reg_fee, target_spons, num_sponsors

    sponsor_list = [], total_spons_received = 0
    FOR s_i = 0 TO num_sponsors - 1 DO
        INPUT s_name, s_amt
        APPEND (s_name, s_amt) TO sponsor_list
        total_spons_received += s_amt
    END FOR

    total_fixed_cost = venue_cost + equip_cost + transport_cost + misc_fixed
    var_cost_per_head = catering_per_head + cert_per_head
    total_event_cost = total_fixed_cost + expected_part * var_cost_per_head
    participant_contrib = expected_part * reg_fee
    total_revenue = participant_contrib + total_spons_received
    spons_shortfall = MAX(0, target_spons - total_spons_received)
    net_surplus = total_revenue - total_event_cost

    uncovered_fixed = MAX(0, total_fixed_cost - total_spons_received)
    contrib_margin = reg_fee - var_cost_per_head
    COMPUTE break_even_count using integer ceiling division (or flag IMPOSSIBLE if contrib_margin <= 0)

    PRINT Cost Breakdown, Revenue & Shortfall, Break-Even Analysis, and 5-Point Scenario Table
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Profitable `National TechFest 2026` with sponsorship shortfall & break-even margin of safety | Fixed `53000`, Var `250/head`, `200` pax @ `450`, Goal `40000`, Sponsors `20k+12k = 32k` | Total Cost `103000`, Rev `122000`, Spons Shortfall `8000`, Surplus `19000`, Break-Even `105` pax (`+95` margin) | Spons Shortfall `8000.00`, Surplus `19000.00`, Break-Even `105 participants` (`+95` margin) | **PASS** |
| **TC-02** | `AI Bootcamp` where fee (`250`) `<` variable cost/head (`300`) | Fixed `18000`, Var `300/head`, `100` pax @ `250`, Goal `15000`, Sponsor `5k` | Total Cost `48000`, Rev `30000`, Spons Shortfall `10000`, Deficit `18000`, Break-Even `IMPOSSIBLE` | Deficit `Rs. 18000.00`, Contribution Margin `Rs. -50.00`, `IMPOSSIBLE (Fee <= Variable Cost/Head)` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: TechFest Hackathon (Profitable Event)
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Workshop with Fee Below Variable Cost
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Campus Event Financial Planning system enables student organizers to model fixed and variable costs, evaluate sponsorship gaps, determine exact break-even registration thresholds, and stress-test attendance scenarios using clean tuple operations, loops, and conditional logic.
