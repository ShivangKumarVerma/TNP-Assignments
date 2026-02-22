arr1 = [1,2,3,4]
arr2 = [3,4,5,6]
arr3 = []

for i in range(0, len(arr1)):
    arr3.append(arr1[i])
for j in range(0, len(arr2)):
    if arr2[j] in arr3:
        continue
    else:
        arr3.append(arr2[j])

print(arr3)