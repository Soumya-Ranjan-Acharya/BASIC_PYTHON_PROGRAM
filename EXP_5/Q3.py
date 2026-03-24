def even_number(lst):
    even_list = []
    for num in lst:
        if num % 2 == 0:
            even_list.append(num)
    return even_list

lst = [1, 2, 3, 4, 5, 6, 7, 8]

result = even_number(lst)

print("original list:", lst)
print("Even values list:", result)