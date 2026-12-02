def high(x ):
    alphabet="abcdefghijklmnopqrstuvwxyz"
    lst=x.split()
    number=[]
    for i in lst:
        y=0
        for j in i:    
            y+=alphabet.index(j)+1
        number.append(y)
    return lst[number.index(max(number))]

# def high(x):
#     return max(x.split(), key=lambda k: sum(ord(c) - 96 for c in k))

print(high("man i need a taxi up to ubud"))