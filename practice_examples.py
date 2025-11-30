# Programming Practice Examples
# Name: Alain
# Collaborators: None

import math

print("Welcome to Programming Practice Examples!")
print("-" * 50)

# ----------------------------
# #1: Area of a Circle
# ----------------------------
print("\nExample 1: Area of a Circle")
radius_str = input("Enter the radius of the circle: ")
radius = float(radius_str)  # Convert from string to number
area = math.pi * (radius ** 2)
print("The area of the circle with radius " + str(radius) + " is: " + str(area))
print("-" * 50)

# ----------------------------
# #2: Expression Solver
# ----------------------------
print("\nExample 2: Expression Solver")

def expression_solver(a, b):
    """Solves (a - b) + (a * b)"""
    return (a - b) + (a * b)

a_str = input("Enter value for a: ")
b_str = input("Enter value for b: ")
a = float(a_str)
b = float(b_str)
result = expression_solver(a, b)
print("The result of (a - b) + (a * b) is: " + str(result))
print("-" * 50)

# ----------------------------
# #3: ASCII Art
# ----------------------------
print("\nExample 3: ASCII Art")

print("We have two pieces of ASCII art. Choose which one to see!")
art_choice = input("Enter 1 for Art #1 or 2 for Art #2: ")

art1 = """
   /\_/\  
  ( o.o ) 
   > ^ < 
"""

art2 = """
   |\_/|                  
   |q p|   /}             
   ( 0 )""" + '"' + """\\           
   |"^"`    |            
   ||_/=\\\\__|
"""

if art_choice == "1":
    print("\nHere is ASCII Art #1:")
    print(art1)
elif art_choice == "2":
    print("\nHere is ASCII Art #2:")
    print(art2)
else:
    print("Invalid choice, please enter 1 or 2.")

print("\nThanks for running all examples! Goodbye!")
