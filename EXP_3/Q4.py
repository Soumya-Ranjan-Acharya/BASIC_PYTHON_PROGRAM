s=input("Enter a string: ")
if s==s[::-1]:
    print("The string is a palindrome.")
elif s[:len(s)//2]==s[len(s)//2:]:
      print("The string is symmetrical.")
else:
      print("The string is not a palindrome.")
