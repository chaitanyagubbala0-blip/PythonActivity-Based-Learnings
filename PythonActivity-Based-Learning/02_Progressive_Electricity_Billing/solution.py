# Problem 2: Progressive Electricity Billing
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

print(border)
print("               PROGRESSIVE ELECTRICITY BILLING & SPIKE ANALYZER")
print(border)
print("Tariff Slabs (per Month):")
print("  0   - 100 units : Rs. 3.00 / unit   |  101 - 200 units : Rs. 4.50 / unit")
print("  201 - 400 units : Rs. 6.50 / unit   |  Above 400 units : Rs. 8.00 / unit")
print("  Fixed Charge    : Rs. 120.00 / month")
print("  Surcharge       : 10% of energy charge if units > 300")
print("  Rebates         : 5% Eco-Rebate if units <= 150 + 2% Early-Pay Rebate")
print(thin_line)

consumer_name = input("Enter Consumer Name   : ").strip()
meter_no = input("Enter Meter Number    : ").strip().upper()

num_months = int(input("Enter number of months to analyze (min 2): "))
while num_months < 2:
    print("  [Error] Enter at least 2 months to perform comparison.")
    num_months = int(input("Enter number of months to analyze (min 2): "))

monthly_records = []
total_units_all = 0.0
total_bill_all = 0.0
max_bill = 0.0

for i in range(num_months):
    print("\n" + thin_line)
    month_name = input("Month #" + str(i + 1) + " Name (e.g., Jan-2026): ").strip()
    units = float(input("  Units Consumed (kWh)        : "))
    while units < 0:
        print("  [Error] Units cannot be negative.")
        units = float(input("  Units Consumed (kWh)        : "))

    early_pay = input("  Prompt Payment? (Y/N)       : ").strip().upper()
    while early_pay not in ("Y", "N"):
        print("  [Error] Enter Y or N.")
        early_pay = input("  Prompt Payment? (Y/N)       : ").strip().upper()

    # Progressive slab computation
    rem = units
    energy_charge = 0.0

    if rem > 400:
        slab4 = rem - 400
        energy_charge += slab4 * 8.00
        rem = 400
    if rem > 200:
        slab3 = rem - 200
        energy_charge += slab3 * 6.50
        rem = 200
    if rem > 100:
        slab2 = rem - 100
        energy_charge += slab2 * 4.50
        rem = 100
    energy_charge += rem * 3.00

    fixed_charge = 120.00
    surcharge = 0.0
    if units > 300:
        surcharge = energy_charge * 0.10

    subtotal = energy_charge + fixed_charge + surcharge

    rebate_rate = 0.0
    if units <= 150:
        rebate_rate += 0.05
    if early_pay == "Y":
        rebate_rate += 0.02

    rebate = subtotal * rebate_rate
    net_bill = subtotal - rebate

    rec = (month_name, units, energy_charge, fixed_charge, surcharge, rebate, net_bill)
    monthly_records.append(rec)

    total_units_all += units
    total_bill_all += net_bill
    if net_bill > max_bill:
        max_bill = net_bill

avg_units = total_units_all / num_months
avg_bill = total_bill_all / num_months

# Display Monthly Comparison Ledger
print("\n" + border)
print(f"CONSUMER: {consumer_name}  |  METER NO: {meter_no}")
print(border)
print(f"{'Month':<11}{'Units':>8}{'Energy':>10}{'Fixed':>8}{'Surchg':>9}{'Rebate':>9}{'Net Bill':>11}  {'Alert'}")
print(thin_line)

spike_months = []
for idx in range(num_months):
    m_name, units, e_chg, f_chg, sur, reb, net = monthly_records[idx]
    alert = "Normal"
    if idx > 0:
        prev_net = monthly_records[idx - 1][6]
        if prev_net > 0:
            mom_increase = ((net - prev_net) / prev_net) * 100.0
        else:
            mom_increase = 0.0
        avg_excess = ((net - avg_bill) / avg_bill) * 100.0 if avg_bill > 0 else 0.0

        if mom_increase > 25.0 or avg_excess > 30.0:
            alert = f"SPIKE (+{mom_increase:.1f}% MoM)"
            spike_months.append((m_name, prev_net, net, mom_increase))
    elif avg_bill > 0 and ((net - avg_bill) / avg_bill) * 100.0 > 30.0:
        avg_excess = ((net - avg_bill) / avg_bill) * 100.0
        alert = f"HIGH (+{avg_excess:.1f}% Avg)"
        spike_months.append((m_name, avg_bill, net, avg_excess))

    print(f"{m_name[:10]:<11}{units:>8.1f}{e_chg:>10.2f}{f_chg:>8.2f}{sur:>9.2f}{reb:>9.2f}{net:>11.2f}  {alert}")

# Pattern Generation: Monthly Bill Bar Chart
print("\n" + thin_line)
print("MONTHLY BILL COMPARISON BAR CHART")
print(thin_line)
for rec in monthly_records:
    m_name, units, e_chg, f_chg, sur, reb, net = rec
    if max_bill > 0:
        bar_len = int((net / max_bill) * 40)
    else:
        bar_len = 0
    if bar_len == 0 and net > 0:
        bar_len = 1
    bar = "#" * bar_len
    print(f"{m_name[:10]:<11} | {bar:<40} Rs. {net:>8.2f}")

# Summary & Unusual Increase Report
print("\n" + border)
print("BILLING ANALYTICS & SPIKE SUMMARY")
print(thin_line)
print(f"  Total Consumption ({num_months} mos) : {total_units_all:.1f} kWh (Avg: {avg_units:.1f} kWh/mo)")
print(f"  Total Billed Amount       : Rs. {total_bill_all:.2f} (Avg: Rs. {avg_bill:.2f}/mo)")
print(f"  Unusual Increases Found   : {len(spike_months)}")
for s_item in spike_months:
    s_month, ref_amt, cur_amt, pct = s_item
    print(f"    -> {s_month}: Rs. {cur_amt:.2f} (up {pct:.1f}% from Rs. {ref_amt:.2f})")
print(border)
