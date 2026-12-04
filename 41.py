# This program creates a module and imports its function.
with open("square_module.py", "w") as f:
    f.write("def square(n):\n    return n * n\n")

import square_module
print("Square =", square_module.square(5))
