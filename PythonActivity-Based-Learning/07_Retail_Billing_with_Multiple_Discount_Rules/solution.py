# Problem 7: Retail Billing with Multiple Discount Rules
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

# Category Tax Table: (Category Name, GST %)
category_taxes = [
    ("GROCERY",     5.0),
    ("APPAREL",    12.0),
    ("ELECTRONICS", 18.0),
    ("BOOKS",       0.0)
]

print(border)
print("              RETAIL BILLING & MULTI-RULE DISCOUNT SYSTEM")
print(border)
print("Tax Categories  : Grocery (5%) | Apparel (12%) | Electronics (18%) | Books (0%)")
print("Discount Rules  : 1. Bulk Item Disc: 5% if qty >= 5")
print("                  2. Threshold Disc: >=2k:5% | >=5k:10% | >=10k:15%")
print("                  3. Loyalty Member: Extra 5%")
print("Concession Cap  : Max Total Discount = min(Rs. 3,000, 20% of Original Gross)")
print(thin_line)

customer_name = input("Customer Name                 : ").strip()
is_member = input("Loyalty Member? (Y/N)         : ").strip().upper()
while is_member not in ("Y", "N"):
    print("  [Error] Enter Y or N.")
    is_member = input("Loyalty Member? (Y/N)         : ").strip().upper()

num_items = int(input("Number of Distinct Products   : "))
while num_items <= 0:
    print("  [Error] Enter at least 1 product.")
    num_items = int(input("Number of Distinct Products   : "))

cart_items = []
original_gross_total = 0.0
total_bulk_discount = 0.0
post_bulk_subtotal = 0.0

for i in range(num_items):
    print("\n" + thin_line)
    print("Item #" + str(i + 1))
    prod_name = input("  Product Name               : ").strip()

    cat_input = input("  Category (Grocery/Apparel/Electronics/Books): ").strip().upper()
    tax_rate = -1.0
    while tax_rate < 0:
        for cat_name, rate in category_taxes:
            if cat_name == cat_input:
                tax_rate = rate
        if tax_rate < 0:
            print("    [Error] Invalid category.")
            cat_input = input("  Category (Grocery/Apparel/Electronics/Books): ").strip().upper()

    unit_price = float(input("  Unit Price (Rs.)           : "))
    while unit_price <= 0:
        print("    [Error] Unit price must be positive.")
        unit_price = float(input("  Unit Price (Rs.)           : "))

    qty = int(input("  Quantity                   : "))
    while qty <= 0:
        print("    [Error] Quantity must be positive.")
        qty = int(input("  Quantity                   : "))

    raw_amount = unit_price * qty
    bulk_disc = raw_amount * 0.05 if qty >= 5 else 0.0
    after_bulk = raw_amount - bulk_disc

    original_gross_total += raw_amount
    total_bulk_discount += bulk_disc
    post_bulk_subtotal += after_bulk

    item_tuple = (prod_name, cat_input, tax_rate, unit_price, qty, raw_amount, bulk_disc, after_bulk)
    cart_items.append(item_tuple)

# Bill-level Threshold Discount on post-bulk subtotal
if post_bulk_subtotal >= 10000.0:
    thresh_rate = 0.15
elif post_bulk_subtotal >= 5000.0:
    thresh_rate = 0.10
elif post_bulk_subtotal >= 2000.0:
    thresh_rate = 0.05
else:
    thresh_rate = 0.0

threshold_discount = post_bulk_subtotal * thresh_rate
loyalty_discount = (post_bulk_subtotal - threshold_discount) * 0.05 if is_member == "Y" else 0.0

raw_total_discount = total_bulk_discount + threshold_discount + loyalty_discount

# Apply Maximum Concession Limit: min(Rs. 3000, 20% of original_gross_total)
pct_cap = original_gross_total * 0.20
max_concession_limit = 3000.0 if 3000.0 < pct_cap else pct_cap

cap_triggered = False
if raw_total_discount > max_concession_limit:
    final_total_discount = max_concession_limit
    cap_triggered = True
else:
    final_total_discount = raw_total_discount

net_taxable_total = original_gross_total - final_total_discount

# Allocate discount proportionally to calculate exact category-specific taxes
# Category accumulator list: [[cat_name, rate, taxable_sum, tax_sum], ...]
cat_summary = [
    ["GROCERY",     5.0, 0.0, 0.0],
    ["APPAREL",    12.0, 0.0, 0.0],
    ["ELECTRONICS", 18.0, 0.0, 0.0],
    ["BOOKS",       0.0, 0.0, 0.0]
]

total_tax = 0.0
final_items = []
for item in cart_items:
    p_name, cat, t_rate, u_price, qty, raw_amt, bulk_d, after_b = item
    share = raw_amt / original_gross_total if original_gross_total > 0 else 0.0
    eff_disc = final_total_discount * share
    taxable_val = raw_amt - eff_disc
    item_tax = taxable_val * (t_rate / 100.0)
    item_final = taxable_val + item_tax
    total_tax += item_tax

    for cs in cat_summary:
        if cs[0] == cat:
            cs[2] += taxable_val
            cs[3] += item_tax

    final_items.append((p_name, cat, t_rate, u_price, qty, raw_amt, eff_disc, taxable_val, item_tax, item_final))

grand_total = net_taxable_total + total_tax

# Print Itemized Retail Invoice
print("\n" + "+" + "=" * 76 + "+")
hdr = f" TAX INVOICE  | Customer: {customer_name[:25]:<25} | Loyalty Member: {is_member:<4}"
print(f"|{hdr:<76}|")
print("+" + "=" * 76 + "+")
print(f"{'Item':<15}{'Cat':<12}{'Qty':>4}{'Price':>9}{'Gross':>10}{'Disc':>9}{'Tax':>8}{'Net':>11}")
print(thin_line)

for f_item in final_items:
    p_name, cat, t_rate, u_price, qty, raw_amt, eff_d, tax_val, i_tax, i_fin = f_item
    print(f"{p_name[:14]:<15}{cat[:11]:<12}{qty:>4}{u_price:>9.2f}{raw_amt:>10.2f}{eff_d:>9.2f}{i_tax:>8.2f}{i_fin:>11.2f}")

print(thin_line)
print("CATEGORY-WISE TAX BREAKDOWN")
print(thin_line)
for cs in cat_summary:
    c_name, c_rate, c_taxable, c_tax = cs
    if c_taxable > 0:
        print(f"  {c_name:<12} (GST {c_rate:>4.1f}%) : Taxable Rs. {c_taxable:>10.2f}  |  Tax Rs. {c_tax:>8.2f}")

print("\n" + border)
print("DISCOUNT & FINAL BILLING SUMMARY")
print(thin_line)
print(f"  Original Gross Total       : Rs. {original_gross_total:>10.2f}")
print(f"  Bulk Item Discounts (5%)   : Rs. {total_bulk_discount:>10.2f}")
print(f"  Threshold Discount ({int(thresh_rate*100):>2}%)   : Rs. {threshold_discount:>10.2f}")
print(f"  Loyalty Member Discount    : Rs. {loyalty_discount:>10.2f}")
print(f"  Combined Eligible Discount : Rs. {raw_total_discount:>10.2f}")
print(f"  Max Concession Limit       : Rs. {max_concession_limit:>10.2f}" + ("  [CAP APPLIED]" if cap_triggered else "  [Within Limit]"))
print(f"  Final Discount Allowed     :-Rs. {final_total_discount:>10.2f}")
print(f"  Net Taxable Amount         : Rs. {net_taxable_total:>10.2f}")
print(f"  Total Category Tax (GST)   :+Rs. {total_tax:>10.2f}")
print(thin_line)
print(f"  GRAND TOTAL PAYABLE        : Rs. {grand_total:>10.2f}")
print(border)
