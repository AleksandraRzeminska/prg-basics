###
#Write a program that counts the number of occurrences
#  of any value from a tuple. Sample result:

#Tuple: 50,20,40,50,30,50
#Value: 50
#Number of occurrences: 3

krotka=(50,20,40,50,30,50)
cos=50

print("Tuple:", end=" ")
for i in krotka:
    print(i, end=",")

print("\nValue:", cos)

print("Number of occurrences:",krotka.count(cos))