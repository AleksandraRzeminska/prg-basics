matrix=[
   [0,0,0],
   [0,0,0],
   [0,0,0]
]

for i in range(len(matrix)):
    matrix[i][i]=1

for row in matrix:
    for cell in row:
        print(cell, end=" ")
    print()