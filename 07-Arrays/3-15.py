###
#Write a program that prints the tuple (10,20,30,40,50) 
# in reverse order. Sample result:

#Tuple: 10,20,30,40,50
#Reverse order: 50,40,30,20,

krotka = (10,20,30,40,50)

print("Tuple:", end=" ")
for i in krotka:
    print(i, end=",")

print("\nReverse order", end=" ")
for i in krotka[::-1]:
    print(i, end=",")