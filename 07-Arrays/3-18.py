def sclarg(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr[1]

def roznica(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr[0]-arr[-1]

def mediana(arr):
    arr=sorted(arr)
    if len(arr)%2!=0:
        return arr[len(arr)//2]
    else:
        suma = arr[len(arr) // 2 - 1] + arr[len(arr)// 2]
        return suma / 2

def naj(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return [arr[0], arr[-1]]

def ciag(arr):
    result = ""
    
    for num in range(len(arr)):
        result += str(arr[num])
        if num < (len(arr)-1):
            result+='-'
            
        
    return result

if __name__ == "__main__":
    print(sclarg([7,3,8,5,2]))
    print(roznica([7,3,8,5,2]))
    print(mediana([7,3,8,5,2,2]))
    print(naj([7,3,8,5,2]))
    print(ciag([7,3,8,5,2]))