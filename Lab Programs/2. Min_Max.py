# Find the maximum and minimum elements in an array

arr = [11, 2, 3, 11, 4, 5, 10]
max = arr[0]
min = arr[0]

# Traverse the array to find maximum and minimum
for i in arr:
    if i > max:
        max = i
    if i < min:
        min = i

# Display the results
print("Max number is:", max)
print("Min number is:", min)