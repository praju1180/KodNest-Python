# This program calculates the average marks of five subjects.
name = input("Enter the student's name: ")
mark1 = float(input("Enter marks in subject 1: "))
mark2 = float(input("Enter marks in subject 2: "))
mark3 = float(input("Enter marks in subject 3: "))
mark4 = float(input("Enter marks in subject 4: "))
mark5 = float(input("Enter marks in subject 5: "))

average = (mark1 + mark2 + mark3 + mark4 + mark5) / 5

print("Student Name:", name)
print("Average:", average)