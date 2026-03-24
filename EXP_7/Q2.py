t = ()
l = []

print("Enter five elements and check whether they are similar or not")

for i in range(0, 5):
    l.append(int(input()))

t = tuple(l)

if len(set(t)) == 1:
    print("All elements are identical")
else:
    print("No all elements are not identical")