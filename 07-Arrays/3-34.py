def f(n):
    matrix=[]
    for i in range(n):
        matrix.append(n*[n*0])
        matrix[i][i]=1
    return matrix


def d(kutas_dawida):
    for kasia in kutas_dawida:
        for dawid in kasia:
            print(dawid, end=" ")
        print()
    
d(f(4))

#print(f(3))