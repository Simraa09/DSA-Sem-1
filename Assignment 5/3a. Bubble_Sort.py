# 3. Write a program to accept array elements from user and perform following operations    
    # a. Create Bubble_Sort Function to sort given array 


def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)
Bubble_Sort(arr)
print("Sorted Array:", arr)

