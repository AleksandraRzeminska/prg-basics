###
#An array contains values: 15, 8, 31, 47, 2, 19. 
# Create a program that calculates and prints the array and the 
# arithmetic mean of array values. Use the “for” loop statement.

arr=[15, 8, 31, 47, 2, 19]
suma=0
for liczba in arr:
    suma+=liczba

średnia = round(suma/len(arr),2)
print(f"{arr}\n{średnia}")