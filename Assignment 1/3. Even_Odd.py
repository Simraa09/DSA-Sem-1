# Count even and odd elements in an array

arr = []
even = 0
odd = 0

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept elements and count even and odd numbers
for i in range(n):
    num = int(input("Enter the number: "))
    arr.append(num)
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

# Display the results
print("Array:", arr)
print("No. of Even nos:", even)
print("No. of Odd nos:", odd)