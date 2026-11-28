def cycle(sequence):
    lst={}
    for key, value in enumerate(sequence):
        lst[key]=value
    
    print(lst.get(1))
    return lst

print(cycle([1,2,3,4,2,3,4]))