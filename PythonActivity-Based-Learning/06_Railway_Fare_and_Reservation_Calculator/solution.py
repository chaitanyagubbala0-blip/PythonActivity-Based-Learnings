# Problem 6: Railway Fare and Reservation Calculator
# Syllabus: Variables, Data Types, Operators, Conditionals, Loops, Strings,
#           Pattern Generation, Lists, Nested Lists, Tuples & Tuple Unpacking

border = "=" * 78
thin_line = "-" * 78

# Class Table: (Code, Name, Multiplier, Reservation Fee, Flat Cancel Fee)
class_table = [
    ("SL", "Sleeper",       1.0, 20.0,  60.0),
    ("3A", "AC 3-Tier",     2.5, 40.0, 120.0),
    ("2A", "AC 2-Tier",     3.8, 50.0, 120.0),
    ("1A", "First Class AC", 6.0, 60.0, 120.0)
]

print(border)
print("              RAILWAY FARE & RESERVATION CALCULATOR")
print(border)
print("Distance Slabs : 0-100km: Rs.0.60 | 101-300: Rs.0.50 | 301-600: Rs.0.45 | >600: Rs.0.40")
print("Travel Classes : SL (1.0x, Rs.20) | 3A (2.5x, Rs.40) | 2A (3.8x, Rs.50) | 1A (6.0x, Rs.60)")
print("Concessions    : <5 yrs: Free | 5-11 yrs: 50% | Senior (M>=60 / F>=58): 40%")
print("Cancellation   : >=48h: Flat Fee | 12-47h: 25% | 4-11h: 50% | <4h: 100% (No Res Refund)")
print(thin_line)

source = input("Source Station               : ").strip()
destination = input("Destination Station          : ").strip()

distance = float(input("Journey Distance (km)        : "))
while distance <= 0:
    print("  [Error] Distance must be positive.")
    distance = float(input("Journey Distance (km)        : "))

t_class = input("Travel Class (SL/3A/2A/1A)   : ").strip().upper()
valid_class = False
class_info = ("", "", 1.0, 0.0, 0.0)
while not valid_class:
    for c_row in class_table:
        if c_row[0] == t_class:
            valid_class = True
            class_info = c_row
    if not valid_class:
        print("  [Error] Choose SL, 3A, 2A, or 1A.")
        t_class = input("Travel Class (SL/3A/2A/1A)   : ").strip().upper()

c_code, c_name, c_mult, res_fee, flat_cancel = class_info

# Compute Base Distance Fare
rem_km = distance
base_dist_fare = 0.0
if rem_km > 600:
    base_dist_fare += (rem_km - 600) * 0.40
    rem_km = 600
if rem_km > 300:
    base_dist_fare += (rem_km - 300) * 0.45
    rem_km = 300
if rem_km > 100:
    base_dist_fare += (rem_km - 100) * 0.50
    rem_km = 100
base_dist_fare += rem_km * 0.60

class_full_fare = base_dist_fare * c_mult

num_pass = int(input("Number of Passengers         : "))
while num_pass <= 0:
    print("  [Error] Must have at least 1 passenger.")
    num_pass = int(input("Number of Passengers         : "))

passengers = []
total_booking_fare = 0.0
total_cancellation_penalty = 0.0
total_refund = 0.0
confirmed_count = 0
cancelled_count = 0

for i in range(num_pass):
    print("\n" + thin_line)
    print("Passenger #" + str(i + 1))
    p_name = input("  Full Name                  : ").strip()
    age = int(input("  Age                        : "))
    while age < 0 or age > 120:
        print("    [Error] Age must be between 0 and 120.")
        age = int(input("  Age                        : "))

    gender = input("  Gender (M/F/O)             : ").strip().upper()
    while gender not in ("M", "F", "O"):
        print("    [Error] Enter M, F, or O.")
        gender = input("  Gender (M/F/O)             : ").strip().upper()

    # Determine Concession
    if age < 5:
        conc_pct = 100.0
        conc_type = "Infant (Free)"
        ticket_fare = 0.0
        p_res_fee = 0.0
    elif age <= 11:
        conc_pct = 50.0
        conc_type = "Child (50%)"
        ticket_fare = class_full_fare * 0.50
        p_res_fee = res_fee
    elif (gender == "M" and age >= 60) or (gender == "F" and age >= 58) or (age >= 60):
        conc_pct = 40.0
        conc_type = "Senior (40%)"
        ticket_fare = class_full_fare * 0.60
        p_res_fee = res_fee
    else:
        conc_pct = 0.0
        conc_type = "Adult (None)"
        ticket_fare = class_full_fare
        p_res_fee = res_fee

    total_p_fare = ticket_fare + p_res_fee
    total_booking_fare += total_p_fare

    cancel_ans = input("  Cancel this ticket? (Y/N)  : ").strip().upper()
    while cancel_ans not in ("Y", "N"):
        print("    [Error] Enter Y or N.")
        cancel_ans = input("  Cancel this ticket? (Y/N)  : ").strip().upper()

    if cancel_ans == "Y":
        cancelled_count += 1
        hrs = float(input("  Hours before departure     : "))
        while hrs < 0:
            print("    [Error] Hours cannot be negative.")
            hrs = float(input("  Hours before departure     : "))

        if ticket_fare == 0:
            penalty = 0.0
            refund = 0.0
        elif hrs >= 48:
            penalty = flat_cancel + p_res_fee
            if penalty > total_p_fare:
                penalty = total_p_fare
            refund = total_p_fare - penalty
        elif hrs >= 12:
            pct_pen = ticket_fare * 0.25
            base_pen = pct_pen if pct_pen > flat_cancel else flat_cancel
            penalty = base_pen + p_res_fee
            if penalty > total_p_fare:
                penalty = total_p_fare
            refund = total_p_fare - penalty
        elif hrs >= 4:
            pct_pen = ticket_fare * 0.50
            base_pen = pct_pen if pct_pen > flat_cancel else flat_cancel
            penalty = base_pen + p_res_fee
            if penalty > total_p_fare:
                penalty = total_p_fare
            refund = total_p_fare - penalty
        else:
            penalty = total_p_fare
            refund = 0.0

        status = f"CANCELLED ({hrs:.0f}h)"
        total_cancellation_penalty += penalty
        total_refund += refund
    else:
        confirmed_count += 1
        status = "CONFIRMED"
        penalty = 0.0
        refund = 0.0

    p_rec = (p_name, age, gender, conc_type, ticket_fare, p_res_fee, total_p_fare, status, penalty, refund)
    passengers.append(p_rec)

# Print Formatted Railway Reservation & Cancellation Ticket
print("\n" + "+" + "=" * 76 + "+")
line1 = f" ELECTRONIC RESERVATION SLIP | Route: {source[:15]} -> {destination[:15]}"
line2 = f" Distance: {distance:>7.1f} km | Class: {c_code} ({c_name:<14}) | Base Fare: Rs.{class_full_fare:>8.2f}"
print(f"|{line1:<76}|")
print(f"|{line2:<76}|")
print("+" + "=" * 76 + "+")
print(f"{'No':<3}{'Passenger':<16}{'Age':>4}{'Concession':<14}{'Fare':>9}{'ResFee':>8}{'Total':>9}  {'Status'}")
print(thin_line)

for idx in range(len(passengers)):
    p_name, age, gen, c_type, t_fare, r_fee, tot, status, pen, ref = passengers[idx]
    print(f"{idx + 1:<3}{p_name[:15]:<16}{age:>4}{c_type:<14}{t_fare:>9.2f}{r_fee:>8.2f}{tot:>9.2f}  {status}")

if cancelled_count > 0:
    print("\n" + thin_line)
    print("CANCELLATION & REFUND BREAKDOWN")
    print(thin_line)
    print(f"{'Passenger':<18}{'Paid(Rs)':>11}{'Penalty(Rs)':>13}{'Refund(Rs)':>13}  {'Status'}")
    print(thin_line)
    for rec in passengers:
        p_name, age, gen, c_type, t_fare, r_fee, tot, status, pen, ref = rec
        if status != "CONFIRMED":
            print(f"{p_name[:17]:<18}{tot:>11.2f}{pen:>13.2f}{ref:>13.2f}  {status}")

net_retained = total_booking_fare - total_refund
print("\n" + border)
print("JOURNEY BILLING SUMMARY")
print(thin_line)
print(f"  Confirmed Passengers       : {confirmed_count} | Cancelled: {cancelled_count}")
print(f"  Gross Booking Value        : Rs. {total_booking_fare:.2f}")
print(f"  Total Cancellation Penalty : Rs. {total_cancellation_penalty:.2f}")
print(f"  Total Refund Issued        : Rs. {total_refund:.2f}")
print(f"  Net Amount Payable/Retained: Rs. {net_retained:.2f}")
print(border)
