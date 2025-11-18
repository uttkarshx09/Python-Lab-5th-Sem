def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    

user_input = input("Enter numbers: ")
arr = [int(x) for x in user_input.split()]

print("Original array:", arr)
bubble_sort(arr)
print("Sorted array:", arr)