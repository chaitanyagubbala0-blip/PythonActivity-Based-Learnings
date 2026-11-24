# Problem 5: Multi-Plan Telecommunications Cost Optimization
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

# Predefined Plans Catalogue:
# (Plan Name, Base Price, Validity Days, Data GB, Calls Min, SMS, Extra/GB, Extra/Min, Extra/SMS)
plans_catalogue = [
    ("Basic Lite",    249.0,  28,  15.0,  300,  100, 20.0, 1.00, 1.00),
    ("Smart Saver",   399.0,  28,  42.0, 1000,  300, 15.0, 0.75, 0.50),
    ("Data Max 56",   699.0,  56, 112.0, 2500, 1000, 10.0, 0.50, 0.25),
    ("Value Quarterly", 999.0, 84, 168.0, 4000, 2000, 10.0, 0.50, 0.25),
    ("Unlimited Pro", 1499.0, 84, 300.0, 9999, 5000,  5.0, 0.25, 0.10)
]

print(border)
print("          MULTI-PLAN TELECOMMUNICATIONS COST OPTIMIZATION")
print(border)
print("Available Telecom Plans:")
print(f"{'Plan Name':<17}{'Base(Rs)':>9}{'Valid':>7}{'Data(GB)':>10}{'Calls':>8}{'SMS':>7}{'Ex/GB':>8}")
print(thin_line)
for plan in plans_catalogue:
    p_name, base, val, data, calls, sms, ex_d, ex_c, ex_s = plan
    print(f"{p_name:<17}{base:>9.0f}{val:>5}d {data:>9.0f}{calls:>8}{sms:>7}{ex_d:>8.0f}")
print(thin_line)

user_name = input("Enter Subscriber Name          : ").strip()
req_validity = int(input("Required Minimum Validity (days): "))
while req_validity <= 0:
    print("  [Error] Validity must be positive.")
    req_validity = int(input("Required Minimum Validity (days): "))

used_data = float(input("Estimated Data Usage (GB)       : "))
while used_data < 0:
    print("  [Error] Data usage cannot be negative.")
    used_data = float(input("Estimated Data Usage (GB)       : "))

used_calls = int(input("Estimated Voice Calls (minutes) : "))
while used_calls < 0:
    print("  [Error] Call minutes cannot be negative.")
    used_calls = int(input("Estimated Voice Calls (minutes) : "))

used_sms = int(input("Estimated SMS Count             : "))
while used_sms < 0:
    print("  [Error] SMS count cannot be negative.")
    used_sms = int(input("Estimated SMS Count             : "))

max_budget = float(input("Maximum Budget (Rs.)            : "))
while max_budget <= 0:
    print("  [Error] Budget must be positive.")
    max_budget = float(input("Maximum Budget (Rs.)            : "))

evaluated_plans = []
eligible_plans = []
max_total_cost = 0.0

for plan in plans_catalogue:
    p_name, base, val, inc_data, inc_calls, inc_sms, ex_d_rate, ex_c_rate, ex_s_rate = plan

    ex_data = used_data - inc_data if used_data > inc_data else 0.0
    ex_calls = used_calls - inc_calls if used_calls > inc_calls else 0
    ex_sms = used_sms - inc_sms if used_sms > inc_sms else 0

    excess_charge = (ex_data * ex_d_rate) + (ex_calls * ex_c_rate) + (ex_sms * ex_s_rate)
    total_cost = base + excess_charge

    if total_cost > max_total_cost:
        max_total_cost = total_cost

    if val < req_validity and total_cost > max_budget:
        status = "REJECTED (Validity & Budget)"
        is_eligible = False
    elif val < req_validity:
        status = "REJECTED (Low Validity)"
        is_eligible = False
    elif total_cost > max_budget:
        status = "REJECTED (Over Budget)"
        is_eligible = False
    else:
        status = "ELIGIBLE"
        is_eligible = True

    eval_rec = (total_cost, p_name, base, excess_charge, val, inc_data, status, is_eligible)
    evaluated_plans.append(eval_rec)
    if is_eligible:
        eligible_plans.append(eval_rec)

# Sort eligible plans manually by Total Cost ascending (tie-break: higher data, longer validity)
n_el = len(eligible_plans)
for i in range(n_el):
    for j in range(0, n_el - i - 1):
        c1, n1, b1, e1, v1, d1, st1, el1 = eligible_plans[j]
        c2, n2, b2, e2, v2, d2, st2, el2 = eligible_plans[j + 1]
        swap = False
        if c2 < c1:
            swap = True
        elif c2 == c1:
            if d2 > d1:
                swap = True
            elif d2 == d1 and v2 > v1:
                swap = True
        if swap:
            eligible_plans[j], eligible_plans[j + 1] = eligible_plans[j + 1], eligible_plans[j]

# Display Evaluation Matrix
print("\n" + border)
print(f"PLAN EVALUATION REPORT FOR: {user_name}")
print(f"Profile: {req_validity}d | {used_data:.1f} GB | {used_calls} min | {used_sms} SMS | Budget: Rs. {max_budget:.2f}")
print(border)
print(f"{'Plan Name':<17}{'Base(Rs)':>10}{'Excess(Rs)':>12}{'Total(Rs)':>11}  {'Status'}")
print(thin_line)

for rec in evaluated_plans:
    tot, p_name, base, ex_chg, val, inc_d, status, is_el = rec
    print(f"{p_name:<17}{base:>10.2f}{ex_chg:>12.2f}{tot:>11.2f}  {status}")

# Pattern Generation: Cost Comparison Chart
print("\n" + thin_line)
print("TOTAL COST COMPARISON BAR CHART")
print(thin_line)
for rec in evaluated_plans:
    tot, p_name, base, ex_chg, val, inc_d, status, is_el = rec
    bar_len = int((tot / max_total_cost) * 35) if max_total_cost > 0 else 0
    if bar_len == 0 and tot > 0:
        bar_len = 1
    marker = "*" if is_el else "x"
    bar = marker * bar_len
    print(f"{p_name:<16} | {bar:<35} Rs. {tot:>8.2f}")
print("  Legend: '*' = Eligible Plan, 'x' = Ineligible Plan")

# Recommendation Summary
print("\n" + border)
print("OPTIMIZATION RECOMMENDATION")
print(thin_line)
if n_el == 0:
    print("  No plan meets both validity and budget constraints.")
    # Find overall cheapest plan regardless of constraints as fallback insight
    cheapest = evaluated_plans[0]
    for rec in evaluated_plans:
        if rec[0] < cheapest[0]:
            cheapest = rec
    print(f"  Lowest-Cost Alternative: {cheapest[1]} at Rs. {cheapest[0]:.2f} ({cheapest[6]})")
else:
    best_tot, best_name, best_base, best_ex, best_val, best_d, _, _ = eligible_plans[0]
    worst_el_tot = eligible_plans[-1][0]
    savings = worst_el_tot - best_tot
    print(f"  RECOMMENDED PLAN   : {best_name}")
    print(f"  Total Effective Cost: Rs. {best_tot:.2f} (Base Rs. {best_base:.2f} + Excess Rs. {best_ex:.2f})")
    print(f"  Validity & Data    : {best_val} days | {best_d:.1f} GB included")
    print(f"  Budget Remaining   : Rs. {max_budget - best_tot:.2f}")
    if n_el > 1:
        print(f"  Savings vs Costliest Eligible Plan ({eligible_plans[-1][1]}): Rs. {savings:.2f}")
print(border)
