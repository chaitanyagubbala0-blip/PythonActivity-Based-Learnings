# Problem 10: Campus Event Financial Planning
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

print(border)
print("               CAMPUS EVENT FINANCIAL PLANNING & BREAK-EVEN SYSTEM")
print(border)

event_name = input("Event Name                         : ").strip()

print("\n--- Fixed Cost Heads (Rs.) ---")
venue_cost = float(input("  Venue Rental Cost                : "))
while venue_cost < 0:
    print("    [Error] Cost cannot be negative.")
    venue_cost = float(input("  Venue Rental Cost                : "))

equip_cost = float(input("  Equipment & AV Setup Cost        : "))
while equip_cost < 0:
    print("    [Error] Cost cannot be negative.")
    equip_cost = float(input("  Equipment & AV Setup Cost        : "))

transport_cost = float(input("  Transport & Logistics Cost       : "))
while transport_cost < 0:
    print("    [Error] Cost cannot be negative.")
    transport_cost = float(input("  Transport & Logistics Cost       : "))

misc_fixed = float(input("  Other Fixed Contingency Cost     : "))
while misc_fixed < 0:
    print("    [Error] Cost cannot be negative.")
    misc_fixed = float(input("  Other Fixed Contingency Cost     : "))

print("\n--- Variable Costs Per Participant (Rs.) ---")
catering_per_head = float(input("  Catering Cost per Participant    : "))
while catering_per_head < 0:
    print("    [Error] Cost cannot be negative.")
    catering_per_head = float(input("  Catering Cost per Participant    : "))

cert_per_head = float(input("  Certificate & Kit per Participant: "))
while cert_per_head < 0:
    print("    [Error] Cost cannot be negative.")
    cert_per_head = float(input("  Certificate & Kit per Participant: "))

print("\n--- Registration & Sponsorship Inputs ---")
expected_part = int(input("  Expected Participant Count       : "))
while expected_part < 0:
    print("    [Error] Count cannot be negative.")
    expected_part = int(input("  Expected Participant Count       : "))

reg_fee = float(input("  Registration Fee per Participant : "))
while reg_fee < 0:
    print("    [Error] Fee cannot be negative.")
    reg_fee = float(input("  Registration Fee per Participant : "))

target_spons = float(input("  Target Sponsorship Goal (Rs.)    : "))
while target_spons < 0:
    print("    [Error] Target cannot be negative.")
    target_spons = float(input("  Target Sponsorship Goal (Rs.)    : "))

num_sponsors = int(input("  Number of Committed Sponsors     : "))
while num_sponsors < 0:
    print("    [Error] Count cannot be negative.")
    num_sponsors = int(input("  Number of Committed Sponsors     : "))

sponsor_list = []
total_spons_received = 0.0
for s_i in range(num_sponsors):
    s_name = input(f"    Sponsor #{s_i + 1} Name              : ").strip()
    s_amt = float(input(f"    Sponsor #{s_i + 1} Pledged Amount    : "))
    while s_amt < 0:
        print("      [Error] Amount cannot be negative.")
        s_amt = float(input(f"    Sponsor #{s_i + 1} Pledged Amount    : "))
    sponsor_list.append((s_name, s_amt))
    total_spons_received += s_amt

# Financial Calculations
fixed_items = [
    ("Venue Rental", venue_cost),
    ("Equipment & AV", equip_cost),
    ("Transport Logistics", transport_cost),
    ("Fixed Contingency", misc_fixed)
]

total_fixed_cost = venue_cost + equip_cost + transport_cost + misc_fixed
var_cost_per_head = catering_per_head + cert_per_head
total_catering = expected_part * catering_per_head
total_cert = expected_part * cert_per_head
total_var_cost = expected_part * var_cost_per_head
total_event_cost = total_fixed_cost + total_var_cost

participant_contrib = expected_part * reg_fee
total_revenue = participant_contrib + total_spons_received
spons_shortfall = target_spons - total_spons_received if target_spons > total_spons_received else 0.0
net_surplus = total_revenue - total_event_cost

# Break-Even Analysis
uncovered_fixed = total_fixed_cost - total_spons_received if total_fixed_cost > total_spons_received else 0.0
contrib_margin = reg_fee - var_cost_per_head

break_even_possible = True
if uncovered_fixed == 0:
    if contrib_margin >= 0:
        break_even_count = 0
    else:
        break_even_possible = False
        break_even_count = -1
elif contrib_margin <= 0:
    break_even_possible = False
    break_even_count = -1
else:
    # Ceiling division without importing math
    whole = int(uncovered_fixed // contrib_margin)
    if whole * contrib_margin < uncovered_fixed:
        break_even_count = whole + 1
    else:
        break_even_count = whole

# Display Comprehensive Financial Plan
print("\n" + "+" + "=" * 76 + "+")
print(f"| CAMPUS EVENT FINANCIAL PLAN : {event_name[:44]:<44} |")
print("+" + "=" * 76 + "+")
print("1. COST STRUCTURE BREAKDOWN")
print(thin_line)
for label, amt in fixed_items:
    print(f"  [Fixed]    {label:<25} : Rs. {amt:>11.2f}")
print(f"  [Variable] Catering ({expected_part} x {catering_per_head:.2f})   : Rs. {total_catering:>11.2f}")
print(f"  [Variable] Cert/Kit ({expected_part} x {cert_per_head:.2f})   : Rs. {total_cert:>11.2f}")
print(thin_line)
print(f"  Total Fixed Cost                     : Rs. {total_fixed_cost:>11.2f}")
print(f"  Total Variable Cost                  : Rs. {total_var_cost:>11.2f}")
print(f"  TOTAL EVENT COST                     : Rs. {total_event_cost:>11.2f}")

print("\n2. REVENUE, SPONSORSHIPS & SHORTFALL ANALYSIS")
print(thin_line)
if len(sponsor_list) > 0:
    for s_name, s_amt in sponsor_list:
        print(f"  Sponsor: {s_name[:27]:<27} : Rs. {s_amt:>11.2f}")
else:
    print("  No committed sponsors recorded.")
print(f"  Total Sponsorship Received           : Rs. {total_spons_received:>11.2f} (Goal: Rs. {target_spons:.2f})")
print(f"  Sponsorship Shortfall                : Rs. {spons_shortfall:>11.2f}")
print(f"  Participant Contributions ({expected_part}x{reg_fee:.0f}): Rs. {participant_contrib:>11.2f}")
print(f"  TOTAL PROJECTED REVENUE              : Rs. {total_revenue:>11.2f}")
if net_surplus >= 0:
    print(f"  PROJECTED FINANCIAL STATUS           : SURPLUS of Rs. {net_surplus:.2f}")
else:
    print(f"  PROJECTED FINANCIAL STATUS           : DEFICIT / SHORTFALL of Rs. {abs(net_surplus):.2f}")

print("\n3. BREAK-EVEN ANALYSIS")
print(thin_line)
print(f"  Uncovered Fixed Cost (after Sponsor) : Rs. {uncovered_fixed:.2f}")
print(f"  Unit Contribution Margin (Fee - Var) : Rs. {contrib_margin:.2f}")
if not break_even_possible:
    print("  Break-Even Registration Count        : IMPOSSIBLE (Fee <= Variable Cost/Head)")
else:
    print(f"  Minimum Registrations to Break Even  : {break_even_count} participants")
    if expected_part >= break_even_count:
        print(f"  Margin of Safety                     : +{expected_part - break_even_count} participants above break-even")
    else:
        print(f"  Registration Gap                     : Need {break_even_count - expected_part} more participants")

# Pattern Generation: Multi-Scenario Projection Table
print("\n4. SCENARIO SENSITIVITY TABLE")
print(thin_line)
print(f"{'Scenario':<14}{'Count':>7}{'Total Cost':>14}{'Total Rev':>14}{'Surplus/Deficit':>18}  {'Visual'}")
print(thin_line)
multipliers = (0.50, 0.75, 1.00, 1.25, 1.50)
for mult in multipliers:
    sc_count = int(expected_part * mult)
    sc_cost = total_fixed_cost + (sc_count * var_cost_per_head)
    sc_rev = total_spons_received + (sc_count * reg_fee)
    sc_net = sc_rev - sc_cost
    tag = f"{int(mult * 100)}% Exp"
    mark = "+" if sc_net >= 0 else "-"
    bar_n = int(abs(sc_net) / 2000.0)
    if bar_n > 10:
        bar_n = 10
    if bar_n == 0 and sc_net != 0:
        bar_n = 1
    print(f"{tag:<14}{sc_count:>7}{sc_cost:>14.2f}{sc_rev:>14.2f}{sc_net:>18.2f}  {mark * bar_n}")
print(border)
