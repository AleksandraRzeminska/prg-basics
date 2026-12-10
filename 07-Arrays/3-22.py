###
#Define a function rand_elem(array) that returns 
# a randomly selected array element. Using the function,
#  print a few randomly selected array elements.

import random

def rand_elem(array):
   index = random.randint(0, len(array) - 1)
   return array[index]

print(rand_elem([2,4,6,7,9,5]))