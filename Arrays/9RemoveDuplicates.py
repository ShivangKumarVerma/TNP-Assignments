arr = [1,1,1,2,3,4,4,5,6,6]
i = 0

while i < len(arr):
    j = i + 1
    while j < len(arr):
        if arr[i] == arr[j]:
            del arr[j]
        else:
            j += 1
    i += 1

print(arr)