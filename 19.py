def palindrome(s):
    return s == s[::-1]

word = input("Enter a string: ")
if palindrome(word):
    print("Palindrome")
else:
    print("Not palindrome")
