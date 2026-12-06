def particion(arr, left, right):
    pivot = arr[right]

    i = left - 1

    for j in range(left, right):
        if  arr[j] <= pivot:
            i = i + 1

            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[right] = arr[right], arr[i + 1]

    return i + 1

def quicksort(arr, left, right):
    if left < right:
        pi = particion(arr, left, right)

        quicksort(arr, left, pi - 1)

        quicksort(arr, pi + 1, right)

arr = [5, 2, 11, 6, 28, 52, 30]
print("UNSORTED ARRAY:")
print(arr)

n = len(arr) - 1
quicksort(arr, 0, n)

print("SORTED ARRAY:")
print(arr)