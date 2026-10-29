# Print an increasing alphabet triangle
n = 5
for i in range(n):
    for j in range(i + 1):
        print(chr(65 + j), end=" ")
    print()
print()


# Print a triangle with repeated alphabets in each row
n = 5
for i in range(n):
    for j in range(i + 1):
        print(chr(65 + i), end=" ")
    print()
print()


# Print a triangle with continuous alphabets
n = 5
num = 0
for i in range(n):
    for j in range(i + 1):
        print(chr(65 + num), end=" ")
        num += 1
    print()
print()