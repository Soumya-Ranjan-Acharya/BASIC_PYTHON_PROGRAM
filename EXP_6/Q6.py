d = {}

n = int(input("Enter number of elements:"))

for i in range(n):
    key = input("Enter key:")
    value = int(input("Enter value:"))
    d[key] = value

print(d)

unique_dict = {}
seen_values = set()

for key, value in d.items():
    if value not in seen_values:
        unique_dict[key] = value
        seen_values.add(value)

print("Dictionary after removing duplicates:")
print(unique_dict)