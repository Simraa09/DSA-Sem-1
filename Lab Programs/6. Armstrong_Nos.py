# Check whether a number is Armstrong or not

num = int(input("Enter number: "))
sum = 0
org = num

# Count the number of digits
len = len(str(num))

# Calculate the sum of digits raised to the power of digit count
while num > 0:
    sum += (num % 10) ** len
    num //= 10

# Compare the sum with the original number
if org == sum:
    print("Armstrong number")
else:
    print("Not Armstrong number")