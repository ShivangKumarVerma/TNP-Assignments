arr = [1,2,3,4,5,7,8,9]
n = len(arr) + 1
SumOfArr = 0
ActualSum = (n*(n+1))/2

for i in range(0, len(arr)):
    SumOfArr += arr[i]

print("Required Number =", ActualSum - SumOfArr)