# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 17: Even/odd using bitwise operator
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = int(input("Enter a number: "))
print(n, "is Odd" if n & 1 else "is Even")
