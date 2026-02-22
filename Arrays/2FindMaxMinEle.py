arr = [7,2,4,5,1,6,9]
min_val = arr[0]
max_val =arr[0]

for i in range(1, len(arr)):
    if arr[i] < min_val:
        min_val = arr[i]
    elif arr[i] > max_val:
        max_val = arr[i]

print("Maximum Value :", max_val)
print("Minimum Value :", min_val)