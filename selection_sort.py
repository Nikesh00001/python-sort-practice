def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx =i
        for j in range(i+1,n):
            if arr[j]<arr[min_idx]:
                min_idx = j
        arr[i],arr[min_idx] = arr[min_idx],arr[i]
    return arr
val=[23,4,7,21,3,2,47,1]
print(selection_sort(val))