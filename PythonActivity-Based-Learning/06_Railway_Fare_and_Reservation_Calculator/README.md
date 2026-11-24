# Problem 06: Railway Fare and Reservation Calculator

## 1. Problem Statement
Develop a Railway Fare and Reservation Calculator that computes ticket fares for a group of passengers traveling together on a specified route and travel class. The system must calculate base distance fares using progressive distance slabs, apply travel-class multipliers and fixed reservation charges, grant age- and gender-based concessions (Infant, Child, Senior Citizen), process ticket cancellations with time-tiered penalties (with non-refundable reservation fees), and print an electronic reservation slip alongside a cancellation/refund breakdown.

---

## 2. Objectives
- Model multi-tier distance slabs and travel-class rate tables using lists of tuples and tuple unpacking.
- Apply demographic concession policies (`<5 yrs`, `5–11 yrs`, Senior `M>=60 / F>=58`).
- Implement time-dependent cancellation penalty slabs (`>=48h`, `12–47h`, `4–11h`, `<4h`) while ensuring reservation charges remain non-refundable.
- Generate a formatted electronic reservation slip and financial settlement summary.

---

## 3. Assumptions
1. **Distance Slabs (Base Fare per km)**:
   - `0 – 100 km`: `Rs. 0.60 / km`
   - `101 – 300 km`: `Rs. 0.50 / km`
   - `301 – 600 km`: `Rs. 0.45 / km`
   - `Above 600 km`: `Rs. 0.40 / km`
2. **Travel Classes** `(Code, Name, Multiplier, Reservation Fee, Flat Cancel Fee)`:
   - `SL` (Sleeper): `1.0x`, `Rs. 20`, Flat Cancel `Rs. 60`
   - `3A` (AC 3-Tier): `2.5x`, `Rs. 40`, Flat Cancel `Rs. 120`
   - `2A` (AC 2-Tier): `3.8x`, `Rs. 50`, Flat Cancel `Rs. 120`
   - `1A` (First Class AC): `6.0x`, `Rs. 60`, Flat Cancel `Rs. 120`
3. **Passenger Concessions** (on class fare before reservation fee):
   - Infant (`< 5 yrs`): `100%` Free (no reservation fee charged)
   - Child (`5–11 yrs`): `50%` concession
   - Senior Citizen (`Male >= 60` or `Female >= 58`): `40%` concession
   - Adult: `0%` concession
4. **Cancellation Penalties**:
   - `>= 48h` before departure: `flat_cancel + reservation_fee`
   - `12h to <48h`: `max(25% of ticket_fare, flat_cancel) + reservation_fee`
   - `4h to <12h`: `max(50% of ticket_fare, flat_cancel) + reservation_fee`
   - `< 4h`: `100%` penalty (`Rs. 0` refund).

---

## 4. Algorithm
1. **Start** and display distance slabs, class table, concession rules, and cancellation policy.
2. Input `source`, `destination`, `distance` (`> 0`), and `t_class` (validated against `class_table`).
3. Unpack `c_code, c_name, c_mult, res_fee, flat_cancel`.
4. Calculate `base_dist_fare` progressively across distance slabs and multiply by `c_mult` to get `class_full_fare`.
5. Input `num_pass` (`> 0`) and initialize `passengers = []` and aggregate counters.
6. **Loop** for each passenger `1..num_pass`:
   - Input `p_name`, `age` (`0..120`), `gender` (`M`/`F`/`O`).
   - Apply age/gender concession to determine `ticket_fare` and `p_res_fee`; compute `total_p_fare`.
   - Ask `cancel_ans` (`Y`/`N`). If `Y`, input `hrs` before departure and compute `penalty` and `refund` per cancellation tier.
   - Append passenger tuple to `passengers` and update confirmed/cancelled totals.
7. Print the boxed Electronic Reservation Slip, Cancellation & Refund Breakdown (if any), and Journey Billing Summary.
8. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input source, destination, distance, class, num_pass/]
    B --> C[Compute Progressive Distance Fare * Class Multiplier]
    C --> D{More passengers?}
    D -- Yes --> E[/Input name, age, gender, cancel Y/N/]
    E --> F[Apply Infant/Child/Senior Concession + Res Fee]
    F --> G{Ticket Cancelled?}
    G -- Yes --> H[/Input hours before departure/]
    H --> I[Apply Time-Slab Cancellation Penalty & Compute Refund]
    G -- No --> J[Mark CONFIRMED, penalty = 0]
    I --> K[Append tuple to passengers]
    J --> K
    K --> D
    D -- No --> L[/Print Reservation Slip, Refund Table & Journey Summary/]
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
| Input route, distance, class, num_pass |
| Compute slab distance fare * c_mult    |
+----------------------------------------+
                    |
                    v
      /---------------------------\
      | For each passenger 1..N   |
      \---------------------------/
                    |
                    v
+----------------------------------------+
| Input name, age, gender                |
| Apply Infant / Child / Senior discount |
| Add reservation fee                    |
+----------------------------------------+
                    |
                    v
          /------------------\
         / Cancel Ticket? Y/N \
         \--------------------/
            | Y             | N
            v               v
+-------------------+  +-----------------+
| Input hours left  |  | Status=CONFIRMED|
| Compute penalty & |  | penalty=0       |
| refund by slab    |  +-----------------+
+-------------------+           |
            |                   |
            +---------+---------+
                      |
                      v
+----------------------------------------+
| Print Electronic Reservation Slip,     |
| Cancellation Table & Billing Summary   |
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
    DEFINE class_table AS list of class tuples
    INPUT source, destination, distance (> 0), valid t_class
    COMPUTE base_dist_fare progressively (>600, 301-600, 101-300, 0-100)
    class_full_fare = base_dist_fare * c_mult

    INPUT num_pass (> 0)
    FOR i = 0 TO num_pass - 1 DO
        INPUT p_name, age, gender
        IF age < 5 THEN ticket_fare = 0, p_res_fee = 0
        ELSE IF age <= 11 THEN ticket_fare = class_full_fare * 0.50, p_res_fee = res_fee
        ELSE IF (gender=="M" AND age>=60) OR (gender=="F" AND age>=58) THEN ticket_fare = class_full_fare * 0.60, p_res_fee = res_fee
        ELSE ticket_fare = class_full_fare, p_res_fee = res_fee

        total_p_fare = ticket_fare + p_res_fee
        INPUT cancel_ans (Y/N)
        IF cancel_ans == "Y" THEN
            INPUT hrs (>= 0)
            COMPUTE penalty and refund by hrs tier (>=48, 12-47, 4-11, <4)
        ELSE
            status = "CONFIRMED", penalty = 0, refund = 0
        END IF
        APPEND passenger tuple TO passengers
    END FOR

    PRINT Electronic Reservation Slip, Cancellation Breakdown, and Billing Summary
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Family 3A booking (`320 km`) with Adult, Senior Female, Child, and 1 mid-window cancellation (`20h`) | `Vijayawada->Hyderabad`, `320 km`, `3A`, `4` pax: Rajesh (`38,M,N`), Sita (`60,F,N`), Aarav (`8,M,N`), Rohan (`29,M,Y,20h`) | Base `3A` = `422.50`; Gross `1469.75`; Rohan penalty `160.00`, refund `302.50`; Net Retained `1167.25` | Gross `1469.75`, Penalty `160.00`, Refund `302.50`, Net Retained `Rs. 1167.25` (`3` Confirmed, `1` Cancelled) | **PASS** |
| **TC-02** | Long-distance 2A (`2180 km`) with Senior, Infant (`3y`), and late cancellation (`6h`) | `Chennai->New Delhi`, `2180 km`, `2A`, `3` pax: Harish (`64,M,N`), Maya (`3,F,N`), Deepak (`42,M,Y,6h`) | Harish `2163.56`, Maya `0.00`, Deepak `3572.60`; Deepak 50% penalty + res = `1811.30`, refund `1761.30`; Net `3974.86` | Gross `5736.16`, Penalty `1811.30`, Refund `1761.30`, Net Retained `Rs. 3974.86` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Family Booking with One Cancellation
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Long Distance 2A with Infant & Late Cancel
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Railway Fare and Reservation Calculator cleanly integrates slab-based distance pricing, class multipliers, demographic concessions, and multi-tier cancellation logic into an intuitive reservation slip generator using tuples, nested structures, conditionals, and loops.
