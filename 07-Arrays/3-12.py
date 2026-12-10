##
#Create a program that prints all unique elements 
# in an array. Sample result:

#Array: 2 3 2 5 8 1 9 8
#Unique elements: 3 5 1 9

arr=[2, 3, 2, 5, 8, 1, 9, 8]
print("Array:", end=" ")
for num in arr:
    print(num, end=" ")

print("\nUnique elements:", end=" ")
for i in arr:
    if arr.count(i) == 1:
        print(i, end=" ")