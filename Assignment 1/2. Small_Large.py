# Find the smallest, second smallest, largest and second largest elements

arr = []

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept array elements
for i in range(n):
    num = int(input("Enter the number: "))
    arr.append(num)

# Remove duplicates and sort the array in ascending order
arr = sorted(set(arr))

# Display the results
print("Array:", arr)
print("Smallest:", arr[0])
print("Second Smallest:", arr[1])
print("Largest:", arr[-1])
print("Second Largest:", arr[-2])