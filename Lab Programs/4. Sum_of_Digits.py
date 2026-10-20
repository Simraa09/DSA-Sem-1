# Calculate the sum of digits of a number

n = int(input("Enter number: "))
sum = 0

# Extract digits and calculate their sum
while n > 0:
    sum += n % 10
    n = n // 10

# Display the result
print("The sum is:", sum)