###
#A two-dimensional array of size 2 by 4 contains integer numbers. 
# Create a program that prints array values in rows and columns.


arr=[[7, 3], 
    [7, 9],
    [2, 9],
    [0, 1]
]

for row in arr:
    for cell in row:
        print(cell, end=" ")

    print()