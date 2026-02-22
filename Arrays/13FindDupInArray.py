arr = [1,1,2,3,3,3,4,5,5,5,6,7,8,8]

visited = []

found = False

for i in range(len(arr)):
    if arr[i] in visited:
        continue
    
    count = 1
    
    for j in range(i + 1, len(arr)):
        if arr[i] == arr[j]:
            count += 1
    
    if count > 1:
        print("Duplicate element:", arr[i], "Count:", count)
        found = True
    
    visited.append(arr[i])

if not found:
    print("No duplicates found.")