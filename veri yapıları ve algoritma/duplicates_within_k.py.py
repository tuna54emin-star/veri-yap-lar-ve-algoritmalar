def check_duplicates_within_k(arr, k):
    s = set()

    for i in range(len(arr)):
        
        if arr[i] in s:
            return True

        s.add(arr[i])

        if len(s) > k:
            s.remove(arr[i-k])

    return False


arr = [10, 5, 3, 4, 3, 5, 6]
print("Yes" if check_duplicates_within_k(arr, 3) else "No")