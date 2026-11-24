# Problem 3: Hospital Billing and Patient Classification
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

print(border)
print("            HOSPITAL BILLING & PATIENT CLASSIFICATION SYSTEM")
print(border)
print("Policy Rules:")
print("  - Validations : Age (0-120), Consultation >= Rs. 100, Insurance (0-80%)")
print("  - Concessions : Senior (Age>=60): 20% Diag+Treat | BPL: 35% Gross |")
print("                  Staff: 25% Consult+Diag (Max Combined Cap: 40% Gross)")
print(thin_line)

num_patients = int(input("Enter number of patients to process: "))
while num_patients <= 0:
    print("  [Error] Must process at least 1 patient.")
    num_patients = int(input("Enter number of patients to process: "))

patient_records = []
total_hospital_revenue = 0.0
total_concessions_given = 0.0

for idx in range(num_patients):
    print("\n" + thin_line)
    print("Patient #" + str(idx + 1))
    p_name = input("  Patient Name                 : ").strip()

    age = int(input("  Age (0-120)                  : "))
    while age < 0 or age > 120:
        print("    [Error] Age must be between 0 and 120.")
        age = int(input("  Age (0-120)                  : "))

    print("  Categories: 1. General  2. Senior  3. BPL  4. Staff")
    cat_choice = input("  Enter Category (General/Senior/BPL/Staff): ").strip().upper()
    while cat_choice not in ("GENERAL", "SENIOR", "BPL", "STAFF"):
        print("    [Error] Invalid category. Choose General, Senior, BPL, or Staff.")
        cat_choice = input("  Enter Category (General/Senior/BPL/Staff): ").strip().upper()

    days = int(input("  Days Admitted (0=Outpatient) : "))
    while days < 0:
        print("    [Error] Days cannot be negative.")
        days = int(input("  Days Admitted (0=Outpatient) : "))

    consult = float(input("  Consultation Fee (>= Rs.100) : "))
    while consult < 100:
        print("    [Error] Minimum consultation fee constraint is Rs. 100.")
        consult = float(input("  Consultation Fee (>= Rs.100) : "))

    num_tests = int(input("  Number of Diagnostic Tests   : "))
    while num_tests < 0:
        print("    [Error] Count cannot be negative.")
        num_tests = int(input("  Number of Diagnostic Tests   : "))

    diag_total = 0.0
    for t_i in range(num_tests):
        t_cost = float(input(f"    Test #{t_i + 1} Charge           : "))
        while t_cost < 0:
            print("      [Error] Charge cannot be negative.")
            t_cost = float(input(f"    Test #{t_i + 1} Charge           : "))
        diag_total += t_cost

    treat = float(input("  Treatment/Procedure Charges  : "))
    while treat < 0:
        print("    [Error] Treatment charge cannot be negative.")
        treat = float(input("  Treatment/Procedure Charges  : "))

    ins_pct = float(input("  Insurance Coverage % (0-80)  : "))
    while ins_pct < 0 or ins_pct > 80:
        print("    [Error] Insurance coverage must be between 0% and 80%.")
        ins_pct = float(input("  Insurance Coverage % (0-80)  : "))

    gross = consult + diag_total + treat

    # Calculate conditional concessions
    concession = 0.0
    if cat_choice == "BPL":
        concession += gross * 0.35
    if cat_choice == "STAFF":
        concession += (consult + diag_total) * 0.25
    if age >= 60 or cat_choice == "SENIOR":
        concession += (diag_total + treat) * 0.20

    # Enforce maximum concession cap (40% of gross)
    max_cap = gross * 0.40
    cap_applied = False
    if concession > max_cap:
        concession = max_cap
        cap_applied = True

    after_concession = gross - concession
    insurance_amt = after_concession * (ins_pct / 100.0)
    net_payable = after_concession - insurance_amt

    # Classify patient according to payment policy
    concession_pct = (concession / gross) * 100.0 if gross > 0 else 0.0
    if net_payable == 0:
        p_class = "Zero-Balance / Fully Covered"
    elif concession_pct >= 25.0:
        p_class = "Subsidized Care"
    elif days == 0 and net_payable <= 5000.0:
        p_class = "Standard Outpatient"
    elif days > 0 and net_payable > 25000.0:
        p_class = "High-Value Inpatient"
    elif net_payable > 15000.0:
        p_class = "Installment Eligible"
    else:
        p_class = "Regular Settlement"

    rec = (p_name, age, cat_choice, days, consult, diag_total, treat,
           gross, concession, insurance_amt, net_payable, p_class, cap_applied)
    patient_records.append(rec)

    total_hospital_revenue += net_payable
    total_concessions_given += concession

# Print Individual Formatted Invoices
for idx in range(len(patient_records)):
    (p_name, age, cat_choice, days, consult, diag_total, treat,
     gross, concession, insurance_amt, net_payable, p_class, cap_applied) = patient_records[idx]

    print("\n" + "+" + "-" * 76 + "+")
    header_line = f" HOSPITAL INVOICE #{idx + 1:<3} | Patient: {p_name[:20]:<20} | Age: {age:<3} | {cat_choice:<8}"
    print(f"|{header_line:<76}|")
    print("+" + "-" * 76 + "+")
    print(f"|   Consultation Fee           : Rs. {consult:>12.2f}                            |")
    print(f"|   Diagnostic Charges         : Rs. {diag_total:>12.2f}                            |")
    print(f"|   Treatment Charges          : Rs. {treat:>12.2f}                            |")
    print(f"|   Gross Bill                 : Rs. {gross:>12.2f}                            |")
    cap_note = " (40% Cap Applied)" if cap_applied else ""
    print(f"|   Policy Concession          :-Rs. {concession:>12.2f}{cap_note:<28}|")
    print(f"|   Insurance Deducted         :-Rs. {insurance_amt:>12.2f}                            |")
    print("+" + "-" * 76 + "+")
    print(f"|   NET PAYABLE                : Rs. {net_payable:>12.2f}                            |")
    print(f"|   PAYMENT CLASSIFICATION     : {p_class:<44}|")
    print("+" + "-" * 76 + "+")

# Print Overall Classification Summary
print("\n" + border)
print("                      PATIENT CLASSIFICATION SUMMARY")
print(border)
print(f"{'Name':<18}{'Cat':<9}{'Days':>5}{'Gross':>11}{'Concess.':>10}{'Net Pay':>11}  {'Classification'}")
print(thin_line)
for rec in patient_records:
    p_name, age, cat, days, con, diag, trt, gross, conc, ins, net, p_class, cap = rec
    print(f"{p_name[:17]:<18}{cat:<9}{days:>5}{gross:>11.2f}{conc:>10.2f}{net:>11.2f}  {p_class}")

print(thin_line)
print(f"  Total Patients Processed : {len(patient_records)}")
print(f"  Total Concessions Granted: Rs. {total_concessions_given:.2f}")
print(f"  Total Net Revenue        : Rs. {total_hospital_revenue:.2f}")
print(border)
