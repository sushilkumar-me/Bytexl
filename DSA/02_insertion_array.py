arr = [10,20,30,40]
pos = 2 
value = 78
arr.append(0)
for i in range(len(arr)-1,pos-1,-1): 
    arr[i] = arr[i-1]
arr[pos] = value 

# to print the array
for i in range(len(arr)): 
    print(arr[i], end=" ")