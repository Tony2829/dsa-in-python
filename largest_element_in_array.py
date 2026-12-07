def largest_element(arr: list) -> int:
    largest = arr[0]
    for i in range(n):
        largest = max(largest, arr[i])

    return largest


n = int(input("Enter no. of elements in the array: "))

print(f"Enter {n} elements: ")

arr = list(map(int, input().split()))

print(f"The largest element in the given array/list is: {largest_element(arr)}")
