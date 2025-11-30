# Name: Alain

import math

# Example 1: Area of a circle
print("Example 1: Area of a Circle")
radius = float(input("Enter radius: "))
area = math.pi * radius * radius
print("Area is:", area)

# Example 2: Expression Solver
print("\nExample 2: Expression Solver")
def expression(a, b):
    return (a - b) + (a * b)

a = float(input("Enter a: "))
b = float(input("Enter b: "))
print("Result is:", expression(a, b))

# Example 3: ASCII Art
print("\nExample 3: ASCII Art")
choice = input("Choose 1 or 2: ")

art1 = """
 /\_/\\
( o.o )
 > ^ <
"""

art2 = """
 |\_/|
 |q p|   /}
 ( 0 )"""\\"""  
 |"^"`    |
 ||_/=\\__|
"""

if choice == "1":
    print(art1)
elif choice == "2":
    print(art2)
else:
    print("Invalid choice")
