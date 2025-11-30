# Name: Alain

import math

# 1: Area of Circle
r = float(input("Radius: "))
print("Area:", math.pi * r * r)

# 2: Expression Solver
def expr(a, b): return (a - b) + (a * b)
a = float(input("a: "))
b = float(input("b: "))
print("Result:", expr(a, b))

# 3: ASCII Art
c = input("Art 1 or 2? ")
art1 = " /\\_/\\\n( o.o )\n > ^ <"
art2 = " |\\_/|\n |q p| /}\n ( 0 )\"\"\\\n |\"^\"` |\n ||_/=\\\\__|"
print(art1 if c=="1" else art2 if c=="2" else "Invalid choice")
