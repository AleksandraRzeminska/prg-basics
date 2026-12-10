###
# An array contains integer numbers: 2, 6, 4, 9, 7. 
# Create a program that prints the array values graphically
# as below. Define a function star(n) that returns the given
# number of asterisks as a string.
# Use a defined function in the program.

arr=[2, 6, 4, 9, 7]

def star(n):

    return n*"*"


for num in arr:
    print(f"{num}: {star(num)}")

