n = int(input("enter number of elements:"))

s1 = set()

for i in range(n):
    s1.add(input("Enter element:"))

s2 = set()

for element in s1:
    s2.add(element)

print("original set:", s1)
print("copied set:", s2)