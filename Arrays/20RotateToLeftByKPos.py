def rotateArr(arr, k):
    n = len(arr)
    
    if n == 0:
        return

    k %= n  # Handle k > n

    temp = [0] * n

    # Copy elements from k to end
    for i in range(n - k):
        temp[i] = arr[k + i]

    # Copy first k elements to the end
    for i in range(k):
        temp[n - k + i] = arr[i]

    # Copy back to original array
    for i in range(n):
        arr[i] = temp[i]


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6]
    k = 2  # rotate left by 2 positions

    rotateArr(arr, k)

    print(*arr)