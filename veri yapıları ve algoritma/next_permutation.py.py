def next_permutation(arr):

    i = len(arr) - 2

    while i >= 0 and arr[i] >= arr[i + 1]:
        i -= 1

    if i >= 0:
        j = len(arr) - 1

        while arr[j] <= arr[i]:
            j -= 1

        # Swap
        arr[i], arr[j] = arr[j], arr[i]

    arr[i+1:] = reversed(arr[i+1:])


arr = [15, 24, 7, 47, 35, 0]
next_permutation(arr)

print(arr)