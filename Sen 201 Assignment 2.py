# Student Result Management System

student_name = input("Enter student name: ")

score1 = float(input("Enter score for Course 1: "))
score2 = float(input("Enter score for Course 2: "))
score3 = float(input("Enter score for Course 3: "))

average = (score1 + score2 + score3) / 3

if average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 45:
    grade = "D"
else:
    grade = "F"

print("\n--- Student Result ---")
print("Name:", student_name)
print("Average Score:", average)
print("Grade:", grade)
