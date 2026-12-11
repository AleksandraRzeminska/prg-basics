


def f(n):
    stack = []
    while n >0:
        reszta = n%2
        stack.append(reszta)
        n//=2

    binarna=""
    while stack:
        binarna+= str(stack.pop())
    return binarna

print(f(18))