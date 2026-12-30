def frm(r):
    if r<0: return 0
    if r>255:return 255
    return r


def rgb(r, g, b):
     return  f"{frm(r):02X}{frm(g):02X}{frm(b):02X}"

print(rgb(-20,275,125))

#  Clever
# def rgb(r, g, b):
#     round = lambda x: min(255, max(x, 0))
#     return ("{:02X}" * 3).format(round(r), round(g), round(b))