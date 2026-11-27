def index_of_smallest(numbers):
    if not numbers:
        return -1

    index_of_smallest = 0 

    for i, num in enumerate(numbers):
        if num < numbers[index_of_smallest]:
            index_of_smallest = i
    
    return index_of_smallest

print(index_of_smallest([8, 3, 12, 1, 7]))
print(index_of_smallest([-3, -10, -1, -6]))
print(index_of_smallest([4, 2, 9, 2]))
print(index_of_smallest([]))          
