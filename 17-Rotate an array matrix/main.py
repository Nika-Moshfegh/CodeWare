def rotate(matrix, direction):
    w=len(matrix)
    h=len(matrix[0])
    print(w,h)
    lst=[[0]*h]*w
    for i in range(0,w):
        for j in range(0,w):
            if direction=="clockwise":
                lst[i][j]=matrix[(w-1)-j][i]
            else:
                lst[i][j]=matrix[j][(w-1)-i]
    return lst

print(
    rotate(
        [
            [1, 2, 3],
            [4, 5, 6],
            
        ], "clockwise"
    )
)