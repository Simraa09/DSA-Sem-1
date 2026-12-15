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
