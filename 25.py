def string_length(s):
    count = 0
    for ch in s:
        count += 1
    return count

print("Length =", string_length(input("Enter string: ")))
