def longest_consec(strarr, k):
    if len(strarr)==0 or k==0 or len(strarr)<k:
        return ""
    lst=[]
    for i in range(len(strarr)-k+1):
        tmp=""
        for j in range(i,k+i):
            tmp+=strarr[j]
            
        lst.append(tmp)
        
    return max(lst,key=len)

print(longest_consec(["zone", "abigail", "theta", "form", "libe", "zas"], 2))