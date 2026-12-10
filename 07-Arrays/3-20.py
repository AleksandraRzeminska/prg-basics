###
#Write a program to separate even and odd numbers of
#  a given array of integers. 
# Put all even numbers first, and then odd numbers.

arr = [7,9,2,4,5,6]

wszystkie=[]

for liczba in arr:
    if liczba%2==0:
        wszystkie.append(liczba)



for liczba in arr:
    if liczba%2!=0:
       wszystkie.append(liczba)

print(arr, wszystkie)