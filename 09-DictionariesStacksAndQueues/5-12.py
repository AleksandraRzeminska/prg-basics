###
#Define a function that takes a string as
#  input and uses a stack to reverse it. Then, write 
# a program to reverse any text entered from the keyboard.

def f(zdanie):
    litery = []
    for char in zdanie:
        litery.append(char)
    wyjscie = ""
    while litery:
        wyjscie+= str(litery.pop())
    return wyjscie

print(f("Mam ładnego psa"))
