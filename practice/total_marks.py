# This program displays a student's total marks in three subjects.
name = input("Enter the student's name: ")
mark1 = float(input("Enter marks in subject 1: "))
mark2 = float(input("Enter marks in subject 2: "))
mark3 = float(input("Enter marks in subject 3: "))

total = mark1 + mark2 + mark3

print("Student Name:", name)
print("Total Marks:", total)