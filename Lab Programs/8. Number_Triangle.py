# Print a number triangle pattern

n = int(input("Enter number: "))

# Generate the number pattern
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()