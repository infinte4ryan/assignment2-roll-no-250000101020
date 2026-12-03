# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 35: Multiplication table
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
