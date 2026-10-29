# Print a decreasing number triangle

n = int(input("Enter number: "))

# Generate the decreasing pattern
for i in range(n, 0, -1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()


# Print an inverted number triangle

n = int(input("Enter number: "))

# Generate the inverted pattern
for i in range(1, n + 1):
    for j in range(n, i - 1, -1):
        print(j, end=" ")
    print()