def bubble_short(arr):
    n=len(arr)
    print("your length is",n)
    for i in range(n): #i =0 dekhi start hunxa
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
            #print("value of i",i)
            #print("value of j",j)
            #print(range(0,n-i-1))
            #print(arr)
    return arr
print("->")
val =[6,5,4,9,7,3,8,2]
#print(val)
print("your value is",bubble_short(val))



