###
# An array contains a list of Polish names:
# Genowefa, Onufry, Celestyna, Alojzy, Pankracy
# Create a program that prints the longest name 
# (consisting of the largest number of characters). 
# Sample result:
# Names: Genowefa Onufry Celestyna Alojzy Pankracy
# Longest name: Celestyna

arr=['Genowefa', 'Onufry', 'Celestyna', 'Alojzy', 'Pankracy']

ilość_liter=[]
for imie in arr:
    ilość_liter.append(len(imie))

najdłuższa=ilość_liter.index(max(ilość_liter))

print("Names:", end=" ")
for name in arr:
    print(name, end=" ")
    
print("\nLongest name:", arr[najdłuższa])