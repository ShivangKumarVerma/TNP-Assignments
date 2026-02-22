arr = [1,4,6,4,7,43,8,9]
sum = 11
flag = False

for i in range(0, len(arr)):
    for j in range(0, len(arr)):
        if i == j:
            continue
        if arr[i] + arr[j] == sum:
            arr = [1,4,6,4,7,43,8,9]
sum = 11
flag = False

for i in range(0, len(arr)):
    for j in range(0, len(arr)):
        if i == j:
            continue
        if arr[i] + arr[j] == sum:
            flag = True
            print("required elements at :", arr[i], ",", arr[j])
            break
    if flag:
        break
if not flag:
    print("Required pair not found")