def scramble(s1, s2):
    if len(s2) > len(s1):
        return False

    count = [0] * 26

    for i in s1:
        count[ord(i) - 97] += 1

    for i in s2:
        idx = ord(i) - 97
        if count[idx] == 0:
            return False
        count[idx] -= 1

    return True

# def scramble(s1,s2):
#     for c in set(s2):
#         if s1.count(c) < s2.count(c):
#             return False
#     return True

s1 = "usrbjsdcxffdjwtwpzm"
s2 = "udffcttjbsd"

print(scramble(s1, s2))