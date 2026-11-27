def largest_even(numbers):
    largest = numbers

    for i in numbers:
        if i % 2 == 0:
            if largest is numbers or i > largest:
                largest = i 

    return largest

print(largest_even([3, 8, 15, 22, 7, 14]))
print(largest_even([-8, -2, -14, -6]))
print(largest_even([1, 3, 5]))
print(largest_even([]))
