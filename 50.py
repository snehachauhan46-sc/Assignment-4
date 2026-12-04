# Create a simple package with two modules.
import os
os.makedirs("student_package", exist_ok=True)
with open("student_package/__init__.py", "w") as f:
    f.write("")
with open("student_package/addition.py", "w") as f:
    f.write("def add(a,b): return a+b\n")
with open("student_package/multiplication.py", "w") as f:
    f.write("def multiply(a,b): return a*b\n")

from student_package.addition import add
from student_package.multiplication import multiply
print("Sum =", add(5, 3))
print("Product =", multiply(5, 3))
