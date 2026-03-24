num = input("Enter a number: ")

rev = num[::-1]

if num == rev:
    print("Palindrome number")
else:
    print("Not a palindrome")