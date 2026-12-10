###
#Define a function compare(array1, array2) that returns 
# True if both arrays are the same or False otherwise. 
# Two arrays are the same if they have the same number of 
# elements and values of elements in cells of arrays with 
# the same index are equal. 
# Then create a program and try to compare the following arrays:


def compare(array1, array2):
    if len(array1) != len(array2):
        return False

    for i in range(len(array1)):
        if array1[i]!=array2[i]:
            return False

    return True

test_cases = [
    (["water", "book", "sky"], ["water", "book", "sky"]),
    ([True, False], [True, False, True]),
    ([5, 3, 1], [5, 3, 1]),
    ([3, 2, 1], [3, 2])
]

for arr1, arr2 in test_cases:
    print("Array1:", end=" ")
    for item in arr1:
        print(item, end=" ")
        
    print("\nArray2:", end=" ")
    for item in arr2:
        print(item, end=" ")
        
    if compare(arr1, arr2):
        print("\nComparison: arrays are the same\n")
    else:
        print("\nComparison: arrays are different\n")    
        