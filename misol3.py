def ortachaTop(*royxat):
    sum=0
    count=0
    for son in royxat:
        sum+=son
        count+=1
    return sum/count
print(ortachaTop(1,2,3,4,5,6,7,8,9))
    