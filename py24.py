# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 24: Greatest of three numbers
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    print("Greatest =", a)
elif b >= a and b >= c:
    print("Greatest =", b)
else:
    print("Greatest =", c)
