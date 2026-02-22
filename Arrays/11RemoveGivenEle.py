arr = [1,1,2,3,4,5,6,6,7,8,6,7]
given_ele = 6
n = len(arr)
for i in range(len(arr) - 1, -1, -1):
    if arr[i] != given_ele:
        continue
    if arr[i] == given_ele:
        del arr[i]

print(arr)