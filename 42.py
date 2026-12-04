# Create a module containing arithmetic functions.
code = "def add(a,b): return a+b\ndef subtract(a,b): return a-b\ndef multiply(a,b): return a*b\ndef divide(a,b): return a/b\n"
with open("arithmetic.py", "w") as f:
    f.write(code)

import arithmetic
print(arithmetic.add(10, 5))
print(arithmetic.subtract(10, 5))
print(arithmetic.multiply(10, 5))
print(arithmetic.divide(10, 5))
