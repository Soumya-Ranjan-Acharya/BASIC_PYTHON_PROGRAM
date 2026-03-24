
lst = [7, 10, 5, 6, 20, 15, 3, 3, 1]

smallest = lst[0]
second_smallest = lst[0]
largest = lst[0]
second_largest = lst[0]

for x in lst:
    if x < smallest:
        second_smallest = smallest
        smallest = x

    elif x > smallest and x < second_smallest:
        second_smallest = x

    if x > largest:
        second_largest = largest

    elif x < largest and x > second_largest:
        second_largest = x

print("second smallest element", second_smallest)
print("second largest element", second_largest)