# Print a right-angled pyramid star pattern

n = int(input("Enter number: "))

# Generate the pyramid pattern
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    for j in range(1, i + 1):
        print("*", end=" ")

    print()