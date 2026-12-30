# This program calculates the area and circumference of a circle.
import math

radius = float(input("Enter the radius: "))

area = math.pi * radius * radius
circumference = 2 * math.pi * radius

print("Area:", round(area, 2))
print("Circumference:", round(circumference, 2))