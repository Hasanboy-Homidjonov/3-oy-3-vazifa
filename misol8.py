def ikkilikSon(n):
    if n==0:
        return "0"
    if n==1:
        return "1"
    return ikkilikSon(n//2)+str(n%2)
print(ikkilikSon(10))
print(ikkilikSon(7))
print(ikkilikSon(11))

