# Calculate the sum of cubes of first N natural numbers

n = int(input("Enter number: "))
sum = 0

# Using a loop
for i in range(1, n + 1):
    sum += i ** 3
print("Sum using loop:", sum)

# Using the mathematical formula
s = ((n * (n + 1)) // 2) ** 2
print("Sum using formula:", s)