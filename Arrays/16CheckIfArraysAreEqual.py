arr1 = [1,2,3,4]
arr2 = [4,3,2,1]

if len(arr1) != len(arr2):
    print("Arrays are not equal.")
else:
    equal = True
    
    for i in range(len(arr1)):
        count1 = 0
        count2 = 0
        
        for j in range(len(arr1)):
            if arr1[j] == arr1[i]:
                count1 += 1
            if arr2[j] == arr1[i]:
                count2 += 1
        
        if count1 != count2:
            equal = False
            break
    
    if equal:
        print("Arrays are equal.")
    else:
        print("Arrays are not equal.")