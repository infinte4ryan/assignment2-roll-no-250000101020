# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 27: Grades using if-elif-else
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

marks = float(input("Enter marks (0-100): "))
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"
print("Grade:", grade)
