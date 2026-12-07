def second_largest_element(arr: list):
    largest = float("-inf")
    second_largest = float("-inf")
    for i in range(n):
        if arr[i] > largest:
            second_largest = largest
            largest = arr[i]
        elif arr[i] > second_largest and arr[i] != largest:
            second_largest = arr[i]

    return second_largest


n = int(input("Enter no. of elements in the array: "))

print(f"Enter {n} elements: ")

arr = list(map(int, input().split()))

print(
    f"The second largest element in the given array/list is: {second_largest_element(arr)}"
)
