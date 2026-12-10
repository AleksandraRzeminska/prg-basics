

array=[[0,0,0,0,0],
     [0,0,0,0,0],
     [0,0,0,0,0],
     [0,0,0,0,0],
     [0,0,0,0,0]] 


for i in range(len(array)):
    for j in range(len(array[i])):
        array[i][j] = (i + 1) * (j + 1)

# Wyświetlenie tablicy w formie tabeli
for row in array:
    for item in row:
        print(f"{item:2}", end=" ")
    print()
    

