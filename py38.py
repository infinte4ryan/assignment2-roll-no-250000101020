# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 38: Sum of digits
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = abs(int(input("Enter an integer: ")))
total = 0
while n > 0:
    total += n % 10
    n //= 10
print("Sum of digits =", total)
