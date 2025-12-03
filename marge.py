def marge(arr):
    if len(arr) >1:
        mid =len(arr) // 2
        left_half=marge(arr[:mid])
        right_half=marge(arr[mid:])
        print(left_half)
        print(right_half)
        marged =[]
        i=j=0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                
                print(f"{i} left_half=>{left_half} and {j} right_half=>{right_half}")
                marged.append(left_half[i])
                i+=1
            else:
                marged.append(right_half[j])
                j+=1
        marged +=left_half[i:]
        marged +=right_half[j:]
        return marged
    else:
            return arr

marge([2,5,1,8,6,9,4,3])




