# Check whether a number is prime or not

num = int(input("Enter number: "))
flag = 0

# Check for factors
for i in range(2, (num // 2) + 1):
    if num % i == 0:
        flag = 1
        break

# Display the result
if num > 1 and flag == 0:
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")