# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 2 | Question 28: Vowel or consonant
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

ch = input("Enter a character: ").lower()
if len(ch) != 1 or not ch.isalpha():
    print("Please enter a single alphabet")
elif ch in "aeiou":
    print("Vowel")
else:
    print("Consonant")
