def minMax(*royxat):
    max=royxat[0]
    min=royxat[0]
    for son in royxat:
        print(son)
        if max<son:
            max=son
        elif min>son:
            min=son
    return min,max
print(minMax(1,2,3,4,5,6,7,8,9)) 