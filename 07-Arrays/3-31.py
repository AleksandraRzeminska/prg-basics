###
#An array contains integer numbers:

#Create a program that finds the smallest and 
# largest values in the array and in which 
# row and column they are located.

arr=[[-38, 19], 
     [5,40],
     [-7,11],
     [29,16]]

miniumum=min(arr[0])
maximum=max(arr[0])
kmin=0
kmax=0
wmin=0
wmax=0

for row in range(len(arr)):
     if min(arr[row]) < miniumum:
         miniumum=min(arr[row])
         kmin = arr[row].index(miniumum)
         wmin = row
     if max(arr[row]) > maximum:
         maximum=max(arr[row])
         kmax = arr[row].index(maximum)
         wmax = row
#gdzie_min= arr.index(-36)
print(miniumum,kmin,wmin)
print(maximum,kmax,wmax)