# Search for an element in an array using Linear Search

arr = []

# Input the number of elements
n = int(input("Enter the no of elements: "))

# Accept array elements
for i in range(n):
    num = int(input("Enter the number: "))
    arr.append(num)

# Input the element to search
search = int(input("Enter number to search: "))

# Search for the element
for i in range(len(arr)):
    if arr[i] == search:
        print("Number found!")
        print("Position of number:", i)
        break
else:
    print("Number not present in arr")