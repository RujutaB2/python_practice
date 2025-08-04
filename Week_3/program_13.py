# Input sides
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

# Sort the sides so that the largest is last
sides = sorted([a, b, c])

# Pythagorean Theorem check
if round(sides[0]**2 + sides[1]**2, 5) == round(sides[2]**2, 5):
    print("It is a right triangle.")
else:
    print("It is NOT a right triangle.")
