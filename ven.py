def comp(array1, array2):
    array1 = [x**2 for x in array1]
    if array1 is None or array2 is None:
        return False
    if sorted(array2) == sorted(array1):
        return True
    else:
        return False

print(comp([1,2,3,], [1,4,9]))
