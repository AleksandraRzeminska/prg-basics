###
#An array contains numbers: -15, 8, -31, 47, -2, 19. 
# Create a program that finds and prints 
# the maximum and minimum number. 
# Do not use available functions.

arr=[-15, 8, -31, 47, -2, 19]

def minbubble(arr):
    n=len(arr)

    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr[0] 

def maxbubble(arr):
    n=len(arr)

    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr[0]

print("Minimum:", minbubble([-15, 8, -31, 47, -2, 19])) 
print("Maximum:", maxbubble([-15, 8, -31, 47, -2, 19]))
