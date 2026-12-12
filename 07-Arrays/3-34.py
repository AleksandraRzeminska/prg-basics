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

print()
#print(f(3))
Bobola =[[1,2,3],[4,5,6],[7,9,0]]
Boboleńka = [[1,2,3,4,5],[6,7,8,9,0]]
def m(sabrina):
    for michal in range(len(sabrina[0])):
        for sabi in range(len(sabrina)):
            print(sabrina[sabi][michal],end =" ")
            
        print()
m(Bobola)
print()
m(Boboleńka)

