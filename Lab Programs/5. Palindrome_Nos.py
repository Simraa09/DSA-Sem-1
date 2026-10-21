# Check whether a number is palindrome or not

num = int(input("Enter number: "))
rev = 0
n = num

# Reverse the number
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

# Compare original and reversed numbers
if n == rev:
    print("Palindrome")
else:
    print("Not palindrome")