def royxatdaBormi(royxat,element):
    if not royxat:
        return False
    
    if royxat[0]==element:
        return True
    
    return royxatdaBormi(royxat[1:],element)

print(royxatdaBormi([3,7,1,9,2,4,5,6],3))  
print(royxatdaBormi([3,7,1,9,10,12,13,14],2))  