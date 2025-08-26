## Binary search 

def binary_search(arr,value): 
    low = 0 
    high = len(arr)-1 
    while low <= high: 
        mid = (low+high)//2 
        if arr[mid] == value: 
            return mid 
        elif arr[mid] < value: 
            low = mid+1
        elif arr[mid] > value: 
            high = mid-1
    return -1
        




arr = [10,20,30,40,50]
value = 10
k = binary_search(arr,value)
print(k)