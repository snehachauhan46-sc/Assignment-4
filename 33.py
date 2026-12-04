def largest(numbers):
    big = numbers[0]
    for n in numbers:
        if n > big:
            big = n
    return big

print(largest([12, 45, 23, 9]))
