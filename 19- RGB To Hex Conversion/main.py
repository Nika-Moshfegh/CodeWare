def x(r):
    if r>255:return 255
    return r
def rgb(r, g, b):
     return  f"{r:X}{g:X}{b:X}"

print(rgb(255,300,0))