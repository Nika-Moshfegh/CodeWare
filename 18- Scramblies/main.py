def scramble(s1, s2):
    
    s1 = "usrbjsdcxffdjwtwpzm"
    s2 = "udffcttjbsd"
    
    # for i in s2:
    #     if i not in s1:
    #         return False
    #     s1=s1.replace(i,'',1)
    # # return all(i in s1 for i in s2)
    # return True
    # s1=sorted(s1)
    # s2=sorted(s2)
    # if s2 in s1:
    #     return True
    # return False

s1 = "usrbjsdcxffdjwtwpzm"
s2 = "udffcttjbsd"
print(scramble(s1, s2))