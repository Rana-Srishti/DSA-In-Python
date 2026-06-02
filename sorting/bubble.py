def bsort(ml):
    for i in range(len(ml)-1,0,-1):
        for j in range(i):
            if ml[j] > ml[j+1]:
                temp = ml[j]
                ml[j] = ml[j+1]
                ml[j+1] = temp
    return ml


l = [4,2,6,5,1,3]
print(bsort(l))