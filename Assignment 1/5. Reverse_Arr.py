# Reverse an array using slicing

arr = []

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept array elements
for i in range(n):
    num = int(input("Enter the number: "))
    arr.append(num)

# Display the original and reversed array
print("Array:", arr)
print("Reversed Array:", arr[::-1])