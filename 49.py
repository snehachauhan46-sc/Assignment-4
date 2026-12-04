# Create a module for marks calculation and import it.
with open("marks_module.py", "w") as f:
    f.write("def total(a,b,c): return a+b+c\ndef average(a,b,c): return (a+b+c)/3\n")

import marks_module
print("Total =", marks_module.total(80, 85, 90))
print("Average =", marks_module.average(80, 85, 90))
