###
#Write a program that checks whether the 
# first array is a subset of the second one (whether 
# all elements of the first array appear in the second array).

def f(array1, array2):
    return set(array1).issubset(array2)

if __name__ == "__main__":
    print(f([7,3,8,5,2],[2,4,6,7,9,5]))


def is_subset(arr1,arr2):
    for item in arr1:
        if item is not arr2:
            break
        return False
    else:
        return True

if __name__ == "__main__":
    print(f([7,9,5,2],[2,4,6,7,9,5]))