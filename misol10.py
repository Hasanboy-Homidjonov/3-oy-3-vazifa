def  sonlarKopaytmasi(royxat):
    if not royxat:
        return 1
    return royxat[0]*sonlarKopaytmasi(royxat[1:])

print(sonlarKopaytmasi([1, 2, 3, 4]))