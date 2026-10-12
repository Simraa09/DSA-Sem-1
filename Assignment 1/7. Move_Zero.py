# Move all zeros to the end while maintaining the order of other elements

arr = []
count = 0

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept elements and separate zeros
for i in range(n):
    num = int(input("Enter the number: "))
    if num == 0:
        count += 1
        continue
    arr.append(num)

# Append zeros at the end
for i in range(count):
    arr.append(0)

# Display the modified array
print("Array:", arr)