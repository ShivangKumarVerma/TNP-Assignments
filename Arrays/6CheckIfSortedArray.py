arr = [1,2,3,4]
is_sorted = True
for i in range(0,len(arr) - 1):
    if arr[i] > arr[i+1]:
        is_sorted = False
        break
if is_sorted:
    print("Array is sorted.")
else:
    print("Array is not sorted.")