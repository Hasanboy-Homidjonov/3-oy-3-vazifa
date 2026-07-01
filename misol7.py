def royxatMaxArgs(*royxat):
    if len(royxat)==1:
        return royxat[0]
    qolgan_qism_max=royxatMaxArgs(*royxat[1:])
    if royxat[0]>qolgan_qism_max:
        return royxat[0]
    else:
        return qolgan_qism_max
print(royxatMaxArgs(4,9,2,7,5))  