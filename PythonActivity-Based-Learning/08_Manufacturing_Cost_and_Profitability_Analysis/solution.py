# Problem 8: Manufacturing Cost and Profitability Analysis
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

print(border)
print("          MANUFACTURING COST & PROFITABILITY ANALYSIS SYSTEM")
print(border)

num_batches = int(input("Enter number of production batches/products: "))
while num_batches <= 0:
    print("  [Error] Enter at least 1 batch.")
    num_batches = int(input("Enter number of production batches/products: "))

batch_records = []
total_plant_cost = 0.0
total_plant_revenue = 0.0
targets_met = 0

for i in range(num_batches):
    print("\n" + thin_line)
    print("Production Batch #" + str(i + 1))
    prod_name = input("  Product Name                   : ").strip()

    units = int(input("  Units Produced                 : "))
    while units <= 0:
        print("    [Error] Units produced must be positive.")
        units = int(input("  Units Produced                 : "))

    mat_qty = float(input("  Raw Material Required (kg)     : "))
    while mat_qty < 0:
        print("    [Error] Quantity cannot be negative.")
        mat_qty = float(input("  Raw Material Required (kg)     : "))

    mat_rate = float(input("  Material Cost per kg (Rs.)     : "))
    while mat_rate < 0:
        print("    [Error] Rate cannot be negative.")
        mat_rate = float(input("  Material Cost per kg (Rs.)     : "))

    wastage_pct = float(input("  Material Wastage (%)           : "))
    while wastage_pct < 0 or wastage_pct >= 100:
        print("    [Error] Wastage must be between 0 and 99.9%.")
        wastage_pct = float(input("  Material Wastage (%)           : "))

    lab_hrs = float(input("  Labour Hours                   : "))
    while lab_hrs < 0:
        print("    [Error] Hours cannot be negative.")
        lab_hrs = float(input("  Labour Hours                   : "))

    lab_rate = float(input("  Labour Rate per Hour (Rs.)     : "))
    while lab_rate < 0:
        print("    [Error] Rate cannot be negative.")
        lab_rate = float(input("  Labour Rate per Hour (Rs.)     : "))

    mach_hrs = float(input("  Machine Hours                  : "))
    while mach_hrs < 0:
        print("    [Error] Hours cannot be negative.")
        mach_hrs = float(input("  Machine Hours                  : "))

    mach_rate = float(input("  Machine Cost per Hour (Rs.)    : "))
    while mach_rate < 0:
        print("    [Error] Rate cannot be negative.")
        mach_rate = float(input("  Machine Cost per Hour (Rs.)    : "))

    overhead = float(input("  Fixed Overhead Cost (Rs.)      : "))
    while overhead < 0:
        print("    [Error] Overhead cannot be negative.")
        overhead = float(input("  Fixed Overhead Cost (Rs.)      : "))

    target_margin = float(input("  Target Profit Margin on Cost(%): "))
    while target_margin < 0:
        print("    [Error] Target margin cannot be negative.")
        target_margin = float(input("  Target Profit Margin on Cost(%): "))

    sell_price = float(input("  Proposed Selling Price/Unit(Rs): "))
    while sell_price <= 0:
        print("    [Error] Selling price must be positive.")
        sell_price = float(input("  Proposed Selling Price/Unit(Rs): "))

    # Cost Calculations
    base_mat_cost = mat_qty * mat_rate
    wastage_cost = base_mat_cost * (wastage_pct / 100.0)
    total_mat_cost = base_mat_cost + wastage_cost
    labour_cost = lab_hrs * lab_rate
    machine_cost = mach_hrs * mach_rate

    total_cost = total_mat_cost + labour_cost + machine_cost + overhead
    unit_cost = total_cost / units

    total_revenue = units * sell_price
    net_profit = total_revenue - total_cost
    actual_margin = (net_profit / total_cost) * 100.0 if total_cost > 0 else 0.0
    required_price = unit_cost * (1.0 + target_margin / 100.0)

    if actual_margin >= target_margin:
        status = "TARGET MET"
        targets_met += 1
    elif net_profit >= 0:
        status = "BELOW TARGET"
    else:
        status = "LOSS"

    rec = (prod_name, units, base_mat_cost, wastage_cost, labour_cost, machine_cost,
           overhead, total_cost, unit_cost, sell_price, required_price,
           total_revenue, net_profit, target_margin, actual_margin, status)
    batch_records.append(rec)

    total_plant_cost += total_cost
    total_plant_revenue += total_revenue

# Detailed Batch Cost & Profitability Reports
for idx in range(len(batch_records)):
    (p_name, units, b_mat, wast, lab, mach, ovh, tot_c, u_cost, s_price,
     req_p, tot_rev, profit, t_marg, a_marg, status) = batch_records[idx]

    print("\n" + "+" + "=" * 76 + "+")
    print(f"| BATCH #{idx + 1:<2} COST SHEET | Product: {p_name[:25]:<25} | Units: {units:<8}|")
    print("+" + "=" * 76 + "+")
    print(f"  Base Material Cost : Rs. {b_mat:>11.2f}   |  Wastage Cost   : Rs. {wast:>10.2f}")
    print(f"  Labour Cost        : Rs. {lab:>11.2f}   |  Machine Cost   : Rs. {mach:>10.2f}")
    print(f"  Fixed Overhead     : Rs. {ovh:>11.2f}   |  TOTAL COST     : Rs. {tot_c:>10.2f}")
    print(thin_line)
    print(f"  Unit Cost (Break-Even): Rs. {u_cost:>9.2f} | Proposed Price : Rs. {s_price:>9.2f}")
    print(f"  Required Price (Target): Rs. {req_p:>8.2f} | Total Revenue  : Rs. {tot_rev:>9.2f}")
    print(f"  Net Profit / Loss  : Rs. {profit:>11.2f}   |  Margin: {a_marg:>6.2f}% vs Target {t_marg:>5.2f}%")
    print(f"  PROFITABILITY VERDICT : {status}")

    # Pattern Generation: Cost Component Breakdown Bar
    print("  Cost Share Breakdown:")
    comp_list = [("Material+Wastage", b_mat + wast), ("Labour", lab), ("Machine", mach), ("Overhead", ovh)]
    for c_label, c_val in comp_list:
        c_pct = (c_val / tot_c) * 100.0 if tot_c > 0 else 0.0
        bars = int(c_pct / 4.0)
        if bars == 0 and c_val > 0:
            bars = 1
        print(f"    {c_label:<17}: {'#' * bars:<25} {c_pct:>5.1f}%")

# Overall Plant Summary
plant_profit = total_plant_revenue - total_plant_cost
plant_margin = (plant_profit / total_plant_cost) * 100.0 if total_plant_cost > 0 else 0.0

print("\n" + border)
print("OVERALL PLANT PROFITABILITY SCORECARD")
print(thin_line)
print(f"{'Product':<18}{'Cost(Rs)':>13}{'Revenue(Rs)':>14}{'Profit(Rs)':>13}{'Margin%':>9}  {'Verdict'}")
print(thin_line)
for rec in batch_records:
    p_name, u, bm, w, l, m, o, tc, uc, sp, rp, tr, pr, tm, am, st = rec
    print(f"{p_name[:17]:<18}{tc:>13.2f}{tr:>14.2f}{pr:>13.2f}{am:>8.2f}%  {st}")
print(thin_line)
print(f"  Batches Meeting Target : {targets_met} / {num_batches}")
print(f"  Total Plant Cost       : Rs. {total_plant_cost:.2f}")
print(f"  Total Plant Revenue    : Rs. {total_plant_revenue:.2f}")
print(f"  Overall Net Profit     : Rs. {plant_profit:.2f} ({plant_margin:.2f}% on cost)")
print(border)
