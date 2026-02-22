arr = [2,5,7,3,8,5,6]
if len(arr) < 2:
    raise ValueError("Array must contain at least two elements")

largest = arr[0]
second_largest = None

for i in range(0, len(arr)):
    if arr[i] > largest:
        second_largest = largest
        largest = arr[i]
    elif arr[i] < largest and (second_largest == None or second_largest < arr[i]):
        second_largest = arr[i]


print("Second Largest Element :", second_largest)