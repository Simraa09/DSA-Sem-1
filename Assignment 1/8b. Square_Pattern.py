# Print a hollow square star pattern

n = 5

for i in range(1, n + 1):
    for j in range(1, n + 1):
        # Print stars along the boundary
        if i == 1 or j == 1 or i == n or j == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()