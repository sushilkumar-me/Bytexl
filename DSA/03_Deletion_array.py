arr = [10,20,30,40]
pos = 1 
n = len(arr)
for i in range(pos,n-1): 
    arr[i] = arr[i+1]
n = n-1
# to print the array 
for i in range(n): 
    print(arr[i], end=" ")