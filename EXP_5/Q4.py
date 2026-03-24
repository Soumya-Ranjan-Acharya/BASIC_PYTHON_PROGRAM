nums = [10, 20, 30, 40, 50]

value = int(input("Enter value to search: "))

check = lambda x: "present in list" if x in nums else "not present in list"

print(check(value))