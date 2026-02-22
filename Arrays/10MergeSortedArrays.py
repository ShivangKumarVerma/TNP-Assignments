arr1 = [1,2,2,3,4,5]
arr2 = [3,4,4,5,6,7]

for i in range(0, len(arr2)):
    arr1.append(arr2[i])

arr1.sort()
print(arr1)