# Problem 4: Employee Payroll and Deduction Analysis
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

print(border)
print("               EMPLOYEE PAYROLL & DEDUCTION ANALYSIS SYSTEM")
print(border)
print("Earnings   : Basic + HRA (20%) + DA (15%) + TA (Rs.2500) + OT (1.5x) + Bonus")
print("Deductions : PF (12% Basic) + Prof Tax (Rs.200 if Gross>15k) + Progressive Tax")
print("Tax Slabs  : <=25k: 0% | 25k-50k: 5% | 50k-100k: 10% | >100k: 20%")
print(thin_line)

num_emp = int(input("Enter number of employees: "))
while num_emp <= 0:
    print("  [Error] Enter a positive number of employees.")
    num_emp = int(input("Enter number of employees: "))

payroll_list = []
total_gross_company = 0.0
total_ded_company = 0.0
total_net_company = 0.0

for i in range(num_emp):
    print("\n" + thin_line)
    print("Employee #" + str(i + 1))
    emp_id = input("  Employee ID            : ").strip().upper()
    name = input("  Employee Name          : ").strip()
    dept = input("  Department             : ").strip()

    basic = float(input("  Basic Pay (Rs.)        : "))
    while basic <= 0:
        print("    [Error] Basic pay must be positive.")
        basic = float(input("  Basic Pay (Rs.)        : "))

    ot_hours = float(input("  Overtime Hours (0-40)  : "))
    while ot_hours < 0 or ot_hours > 40:
        print("    [Error] Overtime hours must be between 0 and 40.")
        ot_hours = float(input("  Overtime Hours (0-40)  : "))

    rating = input("  Performance Rating (A/B/C): ").strip().upper()
    while rating not in ("A", "B", "C"):
        print("    [Error] Rating must be A, B, or C.")
        rating = input("  Performance Rating (A/B/C): ").strip().upper()

    # Earnings Calculation
    hra = basic * 0.20
    da = basic * 0.15
    ta = 2500.00
    hourly_rate = basic / 160.0
    overtime_pay = ot_hours * hourly_rate * 1.5

    if rating == "A":
        incentive = basic * 0.12
    elif rating == "B":
        incentive = basic * 0.06
    else:
        incentive = 0.0

    gross = basic + hra + da + ta + overtime_pay + incentive

    # Progressive Deductions Calculation
    pf = basic * 0.12
    prof_tax = 200.00 if gross > 15000.0 else 0.0

    # Progressive Income Tax Slabs on Gross Salary
    income_tax = 0.0
    if gross > 100000.0:
        income_tax += (gross - 100000.0) * 0.20
        income_tax += 50000.0 * 0.10
        income_tax += 25000.0 * 0.05
    elif gross > 50000.0:
        income_tax += (gross - 50000.0) * 0.10
        income_tax += 25000.0 * 0.05
    elif gross > 25000.0:
        income_tax += (gross - 25000.0) * 0.05

    total_ded = pf + prof_tax + income_tax
    net_salary = gross - total_ded

    emp_tuple = (emp_id, name, dept, rating, basic, hra, da, ta,
                 overtime_pay, incentive, gross, pf, prof_tax,
                 income_tax, total_ded, net_salary)
    payroll_list.append(emp_tuple)

    total_gross_company += gross
    total_ded_company += total_ded
    total_net_company += net_salary

# Generate Formatted Salary Statements (Payslips)
for rec in payroll_list:
    (emp_id, name, dept, rating, basic, hra, da, ta,
     ot_pay, inc, gross, pf, pt, itax, tot_ded, net) = rec

    print("\n" + "+" + "=" * 76 + "+")
    hdr_str = f" SALARY STATEMENT | ID: {emp_id:<8} | Name: {name[:16]:<16} | Dept: {dept[:10]:<10}"
    print(f"|{hdr_str:<76}|")
    print("+" + "=" * 76 + "+")
    print(f"| {'EARNINGS':<36} | {'DEDUCTIONS':<35} |")
    print("+" + "-" * 38 + "+" + "-" * 37 + "+")
    print(f"| Basic Pay          : Rs.{basic:>11.2f}  | Provident Fund (PF)  : Rs.{pf:>9.2f} |")
    print(f"| HRA (20%)          : Rs.{hra:>11.2f}  | Professional Tax     : Rs.{pt:>9.2f} |")
    print(f"| DA (15%)           : Rs.{da:>11.2f}  | Income Tax (Slabs)   : Rs.{itax:>9.2f} |")
    print(f"| Travel Allowance   : Rs.{ta:>11.2f}  |                                     |")
    print(f"| Overtime Pay       : Rs.{ot_pay:>11.2f}  |                                     |")
    print(f"| Incentive (Rate {rating}) : Rs.{inc:>11.2f}  |                                     |")
    print("+" + "-" * 38 + "+" + "-" * 37 + "+")
    print(f"| GROSS SALARY       : Rs.{gross:>11.2f}  | TOTAL DEDUCTIONS     : Rs.{tot_ded:>9.2f} |")
    print("+" + "=" * 76 + "+")
    ded_pct = (tot_ded / gross) * 100.0
    net_pct = 100.0 - ded_pct
    net_bars = int(net_pct / 10)
    ded_bars = 10 - net_bars
    ratio_bar = "[" + ("#" * net_bars) + ("-" * ded_bars) + "]"
    print(f"| NET TAKE-HOME PAY  : Rs.{net:>11.2f}  | Take-Home {ratio_bar} {net_pct:>5.1f}%       |")
    print("+" + "=" * 76 + "+")

# Company Payroll Summary
print("\n" + border)
print("                       COMPANY PAYROLL SUMMARY")
print(border)
print(f"{'EmpID':<9}{'Name':<18}{'Dept':<12}{'Gross':>13}{'Deductions':>13}{'Net Pay':>13}")
print(thin_line)
for rec in payroll_list:
    emp_id, name, dept, r, b, h, d, t, ot, inc, gross, pf, pt, it, tot_ded, net = rec
    print(f"{emp_id:<9}{name[:17]:<18}{dept[:11]:<12}{gross:>13.2f}{tot_ded:>13.2f}{net:>13.2f}")
print(thin_line)
print(f"{'TOTAL':<39}{total_gross_company:>13.2f}{total_ded_company:>13.2f}{total_net_company:>13.2f}")
print(border)
