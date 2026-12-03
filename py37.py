# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 37: Count digits
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = abs(int(input("Enter an integer: ")))
count = 0
if n == 0:
    count = 1
while n > 0:
    count += 1
    n //= 10
print("Number of digits =", count)
