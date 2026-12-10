###
#Write a program that, for the given array of real numbers,
#  prints the number of elements that 
# are greater than the given value entered from the keyboard.

n=int(input('Podaj liczbe: '))

arr=[7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
ilośc=0
for i in arr:
    if i > n:
        ilośc+=1

liczby=[]
for i in arr:
    if i > n:
        liczby.append(i)

print(liczby)

print(ilośc)
