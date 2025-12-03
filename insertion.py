def insertion(arr):
    n = len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and key < arr[j]:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
        print("insertion values",i)
        print(arr)
    return arr
value=[12,4,7,3,8,1,2]
print(insertion(value))

