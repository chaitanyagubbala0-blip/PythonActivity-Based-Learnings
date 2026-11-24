# Problem 9: Multi-Currency Travel Budget Analysis
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

# Supplied Exchange Rates to INR: (Currency Code, Currency Name, Rate to 1 INR)
exchange_rates = [
    ("INR", "Indian Rupee",     1.00),
    ("USD", "US Dollar",       84.50),
    ("EUR", "Euro",            91.20),
    ("GBP", "British Pound",  106.80),
    ("AED", "UAE Dirham",      23.00),
    ("JPY", "Japanese Yen",     0.56),
    ("SGD", "Singapore Dollar", 63.10)
]

categories = ("FLIGHTS", "ACCOMMODATION", "FOOD", "TRANSPORT", "ACTIVITIES", "SHOPPING")

print(border)
print("            MULTI-CURRENCY TRAVEL BUDGET ANALYSIS SYSTEM")
print(border)
print("Supplied Exchange Rates (to INR):")
rate_line = "  "
for code, c_name, rate in exchange_rates:
    rate_line += f"{code}={rate:.2f}  "
print(rate_line)
print("Categories: Flights | Accommodation | Food | Transport | Activities | Shopping")
print(thin_line)

traveler = input("Traveler Name                 : ").strip()
trip_dest = input("Trip Destination              : ").strip()

budget_inr = float(input("Total Planned Budget (INR)    : "))
while budget_inr <= 0:
    print("  [Error] Budget must be positive.")
    budget_inr = float(input("Total Planned Budget (INR)    : "))

conv_fee_pct = float(input("Forex Conversion Fee (%)      : "))
while conv_fee_pct < 0 or conv_fee_pct > 25:
    print("  [Error] Fee % must be between 0 and 25.")
    conv_fee_pct = float(input("Forex Conversion Fee (%)      : "))

num_exp = int(input("Number of Expense Entries     : "))
while num_exp <= 0:
    print("  [Error] Enter at least 1 expense.")
    num_exp = int(input("Number of Expense Entries     : "))

# Category Totals Nested List: [[Category, Total INR], ...]
cat_totals = []
for cat in categories:
    cat_totals.append([cat, 0.0])

expense_records = []
total_base_inr = 0.0
total_fees_inr = 0.0
total_spent_inr = 0.0

for i in range(num_exp):
    print("\n" + thin_line)
    print("Expense #" + str(i + 1))
    desc = input("  Description                : ").strip()

    cat_in = input("  Category                   : ").strip().upper()
    while cat_in not in categories:
        print("    [Error] Choose: Flights, Accommodation, Food, Transport, Activities, or Shopping.")
        cat_in = input("  Category                   : ").strip().upper()

    curr_in = input("  Currency Code (e.g., USD)  : ").strip().upper()
    matched_rate = -1.0
    while matched_rate < 0:
        for code, c_name, rate in exchange_rates:
            if code == curr_in:
                matched_rate = rate
        if matched_rate < 0:
            print("    [Error] Unsupported currency. Available: INR, USD, EUR, GBP, AED, JPY, SGD")
            curr_in = input("  Currency Code (e.g., USD)  : ").strip().upper()

    foreign_amt = float(input(f"  Amount in {curr_in:<4}             : "))
    while foreign_amt < 0:
        print("    [Error] Amount cannot be negative.")
        foreign_amt = float(input(f"  Amount in {curr_in:<4}             : "))

    base_inr = foreign_amt * matched_rate
    fee_inr = 0.0 if curr_in == "INR" else base_inr * (conv_fee_pct / 100.0)
    total_inr = base_inr + fee_inr

    total_base_inr += base_inr
    total_fees_inr += fee_inr
    total_spent_inr += total_inr

    for ct in cat_totals:
        if ct[0] == cat_in:
            ct[1] += total_inr

    exp_tuple = (desc, cat_in, curr_in, foreign_amt, matched_rate, base_inr, fee_inr, total_inr)
    expense_records.append(exp_tuple)

# Find Largest Expense Category & Costliest Single Expense
max_cat_amt = -1.0
largest_cats = []
for cat_name, cat_amt in cat_totals:
    if cat_amt > max_cat_amt:
        max_cat_amt = cat_amt
        largest_cats = [cat_name]
    elif cat_amt == max_cat_amt and cat_amt > 0:
        largest_cats.append(cat_name)

costliest_item = expense_records[0]
for rec in expense_records:
    if rec[7] > costliest_item[7]:
        costliest_item = rec

# Display Expense Ledger
print("\n" + border)
print(f"TRAVEL EXPENSE LEDGER | Traveler: {traveler} | Destination: {trip_dest}")
print(border)
print(f"{'Description':<17}{'Category':<14}{'Curr':<5}{'Foreign':>10}{'Rate':>7}{'Fee(INR)':>10}{'Total(INR)':>12}")
print(thin_line)

for rec in expense_records:
    desc, cat, curr, f_amt, rate, b_inr, f_inr, t_inr = rec
    print(f"{desc[:16]:<17}{cat[:13]:<14}{curr:<5}{f_amt:>10.2f}{rate:>7.2f}{f_inr:>10.2f}{t_inr:>12.2f}")

# Pattern Generation: Category-wise Spending Bar Chart
print("\n" + thin_line)
print("SPENDING BY CATEGORY (BAR CHART)")
print(thin_line)
for cat_name, cat_amt in cat_totals:
    pct = (cat_amt / total_spent_inr) * 100.0 if total_spent_inr > 0 else 0.0
    bar_len = int((cat_amt / max_cat_amt) * 32) if max_cat_amt > 0 else 0
    if bar_len == 0 and cat_amt > 0:
        bar_len = 1
    print(f"{cat_name:<14} | {'#' * bar_len:<32} Rs. {cat_amt:>10.2f} ({pct:>5.1f}%)")

# Budget Comparison & Insights
diff = budget_inr - total_spent_inr
diff_pct = (abs(diff) / budget_inr) * 100.0

largest_str = ""
for idx in range(len(largest_cats)):
    if idx > 0:
        largest_str += ", "
    largest_str += largest_cats[idx]

print("\n" + border)
print("BUDGET VARIANCE & ANALYTICS SUMMARY")
print(thin_line)
print(f"  Planned Budget            : Rs. {budget_inr:>11.2f}")
print(f"  Base Converted Expenses   : Rs. {total_base_inr:>11.2f}")
print(f"  Total Forex Conv. Fees    : Rs. {total_fees_inr:>11.2f}")
print(f"  Total Planned Spending    : Rs. {total_spent_inr:>11.2f}")
if diff > 0:
    print(f"  Budget Status             : UNDER BUDGET by Rs. {diff:.2f} ({diff_pct:.1f}% saved)")
elif diff < 0:
    print(f"  Budget Status             : OVER BUDGET by Rs. {abs(diff):.2f} ({diff_pct:.1f}% excess)")
else:
    print("  Budget Status             : EXACTLY ON BUDGET")
print(f"  Largest Expense Category  : {largest_str} (Rs. {max_cat_amt:.2f})")
print(f"  Highest Single Expense    : {costliest_item[0]} ({costliest_item[2]} {costliest_item[3]:.2f} = Rs. {costliest_item[7]:.2f})")
print(border)
