# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 30: Electricity charges using nested if
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

units = int(input("Enter units consumed: "))
if units >= 0:
    if units <= 100:
        bill = units * 5
    else:
        if units <= 200:
            bill = 100 * 5 + (units - 100) * 7
        else:
            if units <= 300:
                bill = 100 * 5 + 100 * 7 + (units - 200) * 10
            else:
                bill = 100 * 5 + 100 * 7 + 100 * 10 + (units - 300) * 12
    print("Electricity bill = Rs.", bill)
else:
    print("Invalid units")
