def juftSonlarYigindisi(n):
    if n==0:
        return 0
    if n%2==0:
        return n+juftSonlarYigindisi(n-1)
    else:
        return juftSonlarYigindisi(n-1)
print(juftSonlarYigindisi(10))