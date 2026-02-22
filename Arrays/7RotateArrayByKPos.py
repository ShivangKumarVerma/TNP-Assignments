arr = [1,2,3,4,5,6,7]
temparr = []
k = 3
for i in range(0, len(arr)-k):
    temparr.append(arr[i])
del arr[0:len(arr)-k]
for j in range(0, len(temparr)):
    arr.append(temparr[j])
print(arr)