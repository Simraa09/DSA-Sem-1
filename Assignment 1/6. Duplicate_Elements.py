# Remove duplicate elements while preserving the original order

arr = []
unique = []

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept elements and store only unique values
for i in range(n):
    num = int(input("Enter the number: "))
    arr.append(num)
    if num not in unique:
        unique.append(num)

# Display the original and unique arrays
print("Array:", arr)
print("Unique Array:", unique)