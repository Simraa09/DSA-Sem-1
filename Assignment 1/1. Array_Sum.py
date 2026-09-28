# Sum of all elements in an array

arr = []
total = 0

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept elements and calculate their sum
for i in range(n):
    num = int(input("Enter the number: "))
    arr.append(num)
    total += num

# Display the array and its sum
print("Array:", arr)
print("Sum of elements:", total)