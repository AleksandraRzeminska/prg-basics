###
#A two-dimensional array of the size 3 by 5 contains
#  integer numbers. Create a program that swaps the first
#  and the last row. Print array 
# values in rows and columns before and after changes.

arr=[[-38, 19,2,4,5], [5,40,19,23,43],[-7,11,34,65,67]]

arr[0],arr[-1] = arr[-1],arr[0]

for row in arr:
    for cell in row:
        print(cell, end=" ")

    print()

#################
print()

################
for row in arr:
    row[0],row[-1]=row[-1],row[0]


for row in arr:
    for cell in row:
        print(cell, end=" ")

    print()

