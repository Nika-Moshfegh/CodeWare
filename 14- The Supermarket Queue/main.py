def queue_time(customers, n):
    
    if not customers:return 0
    lst=[0]*n

    for i in customers:
        m=min(lst)
        lst[lst.index(m)] += i

    return max(lst)
        
    
    
print(
queue_time([2,3,10], 2)
)
