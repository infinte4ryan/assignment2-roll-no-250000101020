# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 3: Remainder without %
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
remainder = a - (a // b) * b
print("Remainder =", remainder)
