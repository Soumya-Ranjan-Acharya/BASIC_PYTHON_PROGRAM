import math

# Input sides of triangle
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Semi-perimeter
s = (a + b + c) / 2

# Area calculation
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

print("Area of triangle:", area)