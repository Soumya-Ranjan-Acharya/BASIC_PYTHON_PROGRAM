num = input("Enter a 5-digit number: ")

print("digits at odd locations:", )
for i in range(0, len(num), 2):
     print(num[i], end=" ")