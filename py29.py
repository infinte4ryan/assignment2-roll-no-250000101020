# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 29: Divisible by 5 and 11
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

n = int(input("Enter a number: "))
if n % 5 == 0 and n % 11 == 0:
    print(n, "is divisible by both 5 and 11")
elif n % 5 == 0:
    print(n, "is divisible by 5 only")
elif n % 11 == 0:
    print(n, "is divisible by 11 only")
else:
    print(n, "is divisible by neither")
