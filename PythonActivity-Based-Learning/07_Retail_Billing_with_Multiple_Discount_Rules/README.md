# Problem 07: Retail Billing with Multiple Discount Rules

## 1. Problem Statement
Design a Retail Billing and Multi-Rule Discount System that processes a customer's shopping cart across multiple product categories (`Grocery`, `Apparel`, `Electronics`, and `Books`), applies item-level bulk quantity discounts, bill-level threshold discounts, and loyalty member discounts, enforces a strict maximum concession limit, allocates permitted discounts proportionally to calculate exact category-specific GST taxes, and generates an itemized tax invoice.

---

## 2. Objectives
- Manage multi-category tax rates using a list of tuples and nested accumulator lists (`cat_summary`).
- Chain three distinct discount mechanisms (bulk item discount, tiered bill threshold discount, and loyalty membership discount).
- Enforce a dual-condition maximum concession cap (`min(Rs. 3,000, 20% of Original Gross)`).
- Proportionally distribute capped discounts across cart items so category-wise GST calculations remain mathematically consistent.
- Print a boxed itemized tax invoice and discount/tax summary.

---

## 3. Assumptions
1. **Category GST Rates**:
   - `Grocery`: `5%` | `Apparel`: `12%` | `Electronics`: `18%` | `Books`: `0%`
2. **Layered Discount Rules**:
   - **Bulk Item Discount**: `5%` off item gross if `quantity >= 5`.
   - **Bill Threshold Discount** (on post-bulk subtotal): `>= Rs. 10,000`: `15%`; `>= Rs. 5,000`: `10%`; `>= Rs. 2,000`: `5%`; `< Rs. 2,000`: `0%`.
   - **Loyalty Member Discount**: Extra `5%` on `(post_bulk_subtotal - threshold_discount)` if member (`Y`).
3. **Maximum Concession Limit**:
   - `max_concession_limit = min(Rs. 3,000, 20% of Original Gross)`.
   - If `combined_discount > max_concession_limit`, discount is capped and allocated proportionally by each item's share of `original_gross_total`.
4. GST is computed on each item's net taxable value (`raw_amount - effective_discount`).

---

## 4. Algorithm
1. **Start** and display tax categories, discount tiers, and concession cap rules.
2. Input `customer_name`, `is_member` (`Y`/`N`), and `num_items` (`> 0`).
3. **Loop** `i` from `0` to `num_items - 1`:
   - Input `prod_name`, `cat_input` (matched against `category_taxes`), `unit_price`, and `qty`.
   - Compute `raw_amount = unit_price * qty`, `bulk_disc` (`5%` if `qty >= 5`), and `after_bulk`.
   - Accumulate `original_gross_total`, `total_bulk_discount`, and `post_bulk_subtotal`; append tuple to `cart_items`.
4. Determine `thresh_rate` from `post_bulk_subtotal` and compute `threshold_discount` and `loyalty_discount`.
5. Compute `raw_total_discount` and `max_concession_limit = min(3000.0, 0.20 * original_gross_total)`.
6. Cap `final_total_discount` if `raw_total_discount > max_concession_limit`.
7. **Loop** over `cart_items`:
   - Proportionally assign `eff_disc = final_total_discount * (raw_amt / original_gross_total)`.
   - Compute `taxable_val = raw_amt - eff_disc` and `item_tax = taxable_val * (tax_rate / 100)`.
   - Update category totals in `cat_summary` nested list and build `final_items`.
8. Print the boxed itemized Tax Invoice, Category-Wise Tax Breakdown, Discount Summary, and Grand Total Payable.
9. **Stop**.

---

## 5. Flowchart

### Graphical Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[/Input customer_name, is_member, num_items/]
    B --> C{More cart items?}
    C -- Yes --> D[/Input product, category, price, qty/]
    D --> E[Compute raw_amount & 5% bulk discount if qty>=5]
    E --> F[Append item tuple to cart_items]
    F --> C
    C -- No --> G[Compute Threshold Discount & Loyalty Discount]
    G --> H[max_limit = min 3000, 20% of gross]
    H --> I{Combined Discount > max_limit?}
    I -- Yes --> J[Cap discount at max_limit]
    I -- No --> K[Keep combined discount]
    J --> L[Proportional Discount Allocation & Category Tax Calculation]
    K --> L
    L --> M[/Print Itemized Tax Invoice, Category Tax & Grand Total/]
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
| INPUT customer_name, is_member,        |
| num_items (> 0)                        |
+----------------------------------------+
                    |
                    v
      /---------------------------\
      | For each item 1..N        |
      \---------------------------/
                    |
                    v
+----------------------------------------+
| Input name, category, price, qty       |
| Apply 5% bulk discount if qty >= 5     |
| Store tuple in cart_items              |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| Compute Threshold & Loyalty discounts  |
| max_cap = min(3000, 20% original gross)|
+----------------------------------------+
                    |
                    v
       /---------------------------\
      / Combined Disc > max_cap?    \
      \-----------------------------/
          | Yes                | No
          v                    v
+------------------+   +-----------------+
| Cap at max_cap   |   | Use combined    |
| [CAP APPLIED]    |   | discount        |
+------------------+   +-----------------+
          |                    |
          +---------+----------+
                    |
                    v
+----------------------------------------+
| Allocate discount proportionally       |
| Compute category GST & Grand Total     |
| Print Boxed Invoice & Tax Breakdown    |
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
    DEFINE category_taxes = [("GROCERY", 5), ("APPAREL", 12), ("ELECTRONICS", 18), ("BOOKS", 0)]
    INPUT customer_name, is_member (Y/N), num_items (> 0)

    FOR i = 0 TO num_items - 1 DO
        INPUT prod_name, valid cat_input, unit_price, qty
        raw_amount = unit_price * qty
        bulk_disc = raw_amount * 0.05 IF qty >= 5 ELSE 0
        after_bulk = raw_amount - bulk_disc
        UPDATE original_gross_total, total_bulk_discount, post_bulk_subtotal
        APPEND item tuple TO cart_items
    END FOR

    DETERMINE thresh_rate (15% if >=10k, 10% if >=5k, 5% if >=2k, else 0%)
    threshold_discount = post_bulk_subtotal * thresh_rate
    loyalty_discount = (post_bulk_subtotal - threshold_discount) * 0.05 IF is_member == "Y" ELSE 0
    raw_total_discount = total_bulk_discount + threshold_discount + loyalty_discount

    max_concession_limit = MIN(3000.0, original_gross_total * 0.20)
    final_total_discount = MIN(raw_total_discount, max_concession_limit)

    FOR EACH item IN cart_items DO
        eff_disc = final_total_discount * (raw_amt / original_gross_total)
        taxable_val = raw_amt - eff_disc
        item_tax = taxable_val * (t_rate / 100)
        UPDATE cat_summary AND total_tax
    END FOR

    PRINT boxed Tax Invoice, Category-Wise GST Breakdown, Discount Summary, Grand Total
END
```

---

## 7. Python Source Code
Full source file: [`solution.py`](solution.py)

---

## 8. Test Cases

| TC ID | Scenario | Key Inputs | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | High-value loyalty purchase triggering `Rs. 3,000` concession cap | `Swathi Krishna`, Member `Y`, `3` items: Smart TV (`Electronics`, `18000x1`), Shirts (`Apparel`, `800x6`), Rice (`Grocery`, `120x10`) | Gross `24000`, Combined Disc `4862.25` capped at `3000.00`, Taxable `21000`, GST `3391.50`, Grand Total `24391.50` | Combined `4862.25` -> `[CAP APPLIED]` `3000.00`; GST `3391.50`; Grand Total `Rs. 24391.50` | **PASS** |
| **TC-02** | Moderate non-member purchase within concession cap (`Books` 0% + `Apparel` 12%) | `Rahul Bose`, Member `N`, `2` items: Textbook (`Books`, `550x4`), Shoes (`Apparel`, `1600x2`) | Gross `5400`, Threshold `10%` (`540.00` < `1080.00` cap), Taxable `4860`, GST `345.60`, Grand Total `5205.60` | Discount `540.00` (`[Within Limit]`), GST `345.60`, Grand Total `Rs. 5205.60` | **PASS** |

---

## 9. Output Screenshots

### Test Case 1: Multi-Category Invoice Triggering Concession Cap
![Test Case 1 Output](screenshots/test_case_1.png)

### Test Case 2: Moderate Non-Member Purchase Within Cap
![Test Case 2 Output](screenshots/test_case_2.png)

---

## 10. Conclusion
The Retail Billing with Multiple Discount Rules system handles complex, layered retail promotions alongside strict maximum concession safeguards and exact category-level tax attribution. Using only core Python lists, nested lists, tuples, conditionals, and loops, it produces transparent, audit-ready retail tax invoices.
