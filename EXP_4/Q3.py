lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(lst)

for i in range(0, len(lst)):
    if (lst[i] % 2 != 0):
        lst[i] += 5

print("increased by 5")