def partition(A, low, high):

    mid = (low + high) // 2
    pivot = A[mid]

    i = low
    j = high

    while i <= j:

        while A[i] < pivot:
            i += 1

        while A[j] > pivot:
            j -= 1

        if i <= j:
            A[i], A[j] = A[j], A[i]

            i += 1
            j -= 1

    return i


def quickSort(A, low, high):

    if low < high:

        pi = partition(A, low, high)

        quickSort(A, low, pi - 1)
        quickSort(A, pi, high)


A = [8, 17, 22, 12, 0, 9, 16]

print("Unsorted Array:")
print(A)

quickSort(A, 0, len(A) - 1)

print("Sorted Array:")
print(A)