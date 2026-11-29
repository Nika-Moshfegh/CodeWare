def cycle(sequence):
    lst={}
    if len(set(sequence))==len(sequence): return []
    for key, value in enumerate(sequence):
        if value in lst:
            return [lst[value],key-lst[value]]
        lst[value]=key
        

# def cycle(sequence):
#     for j, x in enumerate(sequence):
#         i = sequence.index(x)
#         if 0 <= i < j:
#             return [i, j - i]
#     return []


print(cycle([1,2,3,4,2,3,4]))