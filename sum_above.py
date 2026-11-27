def sum_above(numbers, limit):
    count = 0
    for faith in numbers:
        if faith > limit:
            count += faith
    
    return count
print(sum_above([10, 3, 25, 8, 40], 9))
print(sum_above([-5, 4, -1, 6], -2))
print(sum_above([1, 2, 3], 10))
print(sum_above([], 5))
