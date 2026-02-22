arr = [2,3,4,4,4,2,3,1,5,5,5]
n = len(arr)

visited = [False] * n

for i in range(n):
    if visited[i]:
        continue

    count = 1
    for j in range(i + 1, n):
        if arr[i] == arr[j]:
            count += 1
            visited[j] = True

    print(arr[i], "→", count)
