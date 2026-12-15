arr = [5, 9, 17, 23, 25, 45, 59, 63, 71, 89]
key = int(input("Enter element to search: "))
low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2
    if key == arr[mid]:
        print(f"Element found at position {mid}!")
        break
    elif key > arr[mid]:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found!")

# Same question using function
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if key == arr[mid]:
            return mid     # returning the index of found element
        elif key > arr[mid]:
            low = mid + 1  # Discard left half
        else:
            high = mid - 1 # Discard right half
    return -1   # key not found
num = [5, 9, 17, 23, 25, 45, 59, 63, 71, 89]
print(binary_search(num, 59))
print(binary_search(num, 60))