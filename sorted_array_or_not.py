def sorted_or_not(arr):
    for i in range(0, len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


n = int(input("Enter number of elements: "))

print(f"Add {n} elements in the array: ")

arr = list(map(int, input().split()))

res = sorted_or_not(arr)

if res:
    print("Array is sorted")
else:
    print("Array is not sorted")
