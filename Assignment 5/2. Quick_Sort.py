# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

partitions = 0
swaps = 0

def partition(arr, low, high):
    global partitions, swaps
    partitions += 1

    pivot = arr[low]
    i = low + 1
    j = high
    while True:
        while i <= j and arr[i] <= pivot:
            i += 1
        while i <= j and arr[j] >= pivot:
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            swaps += 1
        else:
            break
    arr[low], arr[j] = arr[j], arr[low]
    swaps += 1
    return j

def quick_sort(arr, low, high):
    if low < high:
        pivot = partition(arr, low, high)
        quick_sort(arr, low, pivot - 1)
        quick_sort(arr, pivot + 1, high)

n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)
quick_sort(arr, 0, n - 1)
print("Sorted Array:", arr)
print("Number of Partitions:", partitions)
print("Number of Swaps:", swaps) 