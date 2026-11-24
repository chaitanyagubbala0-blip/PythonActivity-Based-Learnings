# Problem 1: University Scholarship Allocation
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

print(border)
print("              UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM")
print(border)
print("Eligibility Rules:")
print("  1. Aggregate Marks >= 75.0%       2. Every Subject Mark >= 60")
print("  3. Attendance >= 80.0%            4. Annual Family Income <= Rs. 500,000")
print("Tie-Break Order: Higher Aggregate > Lower Income > Higher Attendance >")
print("                 Higher Min Subject Mark > Alphabetical Name")
print(thin_line)

total_seats = int(input("Enter total number of scholarships available: "))
while total_seats < 0:
    print("  [Error] Seats cannot be negative. Try again.")
    total_seats = int(input("Enter total number of scholarships available: "))

num_applicants = int(input("Enter number of applicants to evaluate: "))
while num_applicants <= 0:
    print("  [Error] Number of applicants must be positive.")
    num_applicants = int(input("Enter number of applicants to evaluate: "))

subjects = ("Mathematics", "Physics", "Computer Sci", "English", "Chemistry")
eligible_list = []
ineligible_list = []

for idx in range(num_applicants):
    print("\n" + thin_line)
    print("Applicant #" + str(idx + 1))
    name = input("  Full Name              : ").strip()
    roll = input("  Roll Number            : ").strip().upper()

    marks = []
    total_marks = 0.0
    min_mark = 100.0
    for subj in subjects:
        m = float(input("  Mark in " + subj + " (0-100): "))
        while m < 0 or m > 100:
            print("    [Error] Mark must be between 0 and 100.")
            m = float(input("  Mark in " + subj + " (0-100): "))
        marks.append(m)
        total_marks += m
        if m < min_mark:
            min_mark = m

    aggregate = total_marks / len(subjects)

    attendance = float(input("  Attendance (%)         : "))
    while attendance < 0 or attendance > 100:
        print("    [Error] Attendance must be between 0 and 100.")
        attendance = float(input("  Attendance (%)         : "))

    income = float(input("  Annual Family Income   : "))
    while income < 0:
        print("    [Error] Income cannot be negative.")
        income = float(input("  Annual Family Income   : "))

    # Evaluate eligibility criteria
    reasons = []
    if aggregate < 75.0:
        reasons.append("Agg<75%")
    if min_mark < 60.0:
        reasons.append("SubMin<60")
    if attendance < 80.0:
        reasons.append("Att<80%")
    if income > 500000.0:
        reasons.append("Inc>5L")

    if len(reasons) == 0:
        record = (aggregate, income, attendance, min_mark, name, roll, marks)
        eligible_list.append(record)
    else:
        reason_str = ""
        for r_i in range(len(reasons)):
            if r_i > 0:
                reason_str += ", "
            reason_str += reasons[r_i]
        ineligible_record = (name, roll, aggregate, min_mark, attendance, income, reason_str)
        ineligible_list.append(ineligible_record)

# Sort eligible applicants using Bubble Sort and Tie-Breaking Rules
n_elig = len(eligible_list)
for i in range(n_elig):
    for j in range(0, n_elig - i - 1):
        agg1, inc1, att1, min1, name1, roll1, m1 = eligible_list[j]
        agg2, inc2, att2, min2, name2, roll2, m2 = eligible_list[j + 1]

        swap = False
        if agg2 > agg1:
            swap = True
        elif agg2 == agg1:
            if inc2 < inc1:
                swap = True
            elif inc2 == inc1:
                if att2 > att1:
                    swap = True
                elif att2 == att1:
                    if min2 > min1:
                        swap = True
                    elif min2 == min1 and name2.lower() < name1.lower():
                        swap = True

        if swap:
            eligible_list[j], eligible_list[j + 1] = eligible_list[j + 1], eligible_list[j]

# Display Ranked Eligible List and Allocation Status
print("\n" + border)
print("                    RANKED ELIGIBLE APPLICANTS & ALLOCATION")
print(border)

awarded_count = 0
waitlist_count = 0

if n_elig == 0:
    print("  No applicants satisfied all eligibility criteria.")
else:
    print(f"{'Rank':<5}{'Roll':<10}{'Name':<18}{'Agg%':>7}{'Min':>6}{'Att%':>7}{'Income':>10}  {'Status'}")
    print(thin_line)
    for rank_idx in range(n_elig):
        agg, inc, att, min_m, name, roll, marks = eligible_list[rank_idx]
        rank = rank_idx + 1
        if rank <= total_seats:
            awarded_count += 1
            if agg >= 90.0 and inc <= 250000.0:
                status = "AWARDED (100% Waiver)"
            else:
                status = "AWARDED (50% Waiver)"
        else:
            waitlist_count += 1
            status = "WAITLISTED"
        print(f"{rank:<5}{roll:<10}{name[:17]:<18}{agg:>6.2f}%{min_m:>6.1f}{att:>6.1f}%{inc:>10.0f}  {status}")

    # Pattern generation: Visual Aggregate Score Chart
    print("\n" + thin_line)
    print("AGGREGATE PERFORMANCE BAR CHART (Each '#' = 2.5%)")
    print(thin_line)
    for rank_idx in range(n_elig):
        agg, inc, att, min_m, name, roll, marks = eligible_list[rank_idx]
        bar_len = int(agg / 2.5)
        bar = "#" * bar_len
        print(f"Rank {rank_idx + 1:<2} {name[:14]:<15} | {bar:<40} ({agg:.2f}%)")

# Display Ineligible List
print("\n" + border)
print("                         INELIGIBLE APPLICANTS")
print(border)
if len(ineligible_list) == 0:
    print("  All applicants were eligible.")
else:
    print(f"{'Roll':<10}{'Name':<18}{'Agg%':>7}{'Min':>6}{'Att%':>7}{'Income':>10}  {'Reason(s)'}")
    print(thin_line)
    for rec in ineligible_list:
        name, roll, agg, min_m, att, inc, reason_str = rec
        print(f"{roll:<10}{name[:17]:<18}{agg:>6.2f}%{min_m:>6.1f}{att:>6.1f}%{inc:>10.0f}  {reason_str}")

# Summary Footer
print("\n" + border)
print("ALLOCATION SUMMARY")
print(thin_line)
print(f"  Total Applicants   : {num_applicants}")
print(f"  Eligible Count     : {n_elig}")
print(f"  Scholarships Given : {awarded_count} / {total_seats}")
print(f"  Waitlisted         : {waitlist_count}")
print(f"  Ineligible         : {len(ineligible_list)}")
print(border)
