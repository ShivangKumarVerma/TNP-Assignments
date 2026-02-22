arr1 = [4,5,5,6,7,7,8]
arr2 = [5,6,7,7,8,9,10]
arr3 = []

for i in range(0, len(arr1)):
    for j in range(0, len(arr2)):
        if i == j:
            continue
        elif arr1[i] in arr3:
            continue
        elif arr1[i] == arr2[j]:
            arr3.append(arr1[i])

print(arr3)