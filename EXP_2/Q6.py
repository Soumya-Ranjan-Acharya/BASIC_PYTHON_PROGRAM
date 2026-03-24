s = input("Enter a string: ")

print("Reversed string:",  s[::-1])
vowels = 0
consonants = 0

for ch in s.lower():  
    if ch.isalpha():   
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("vowels:", vowels)
print("consonants:", consonants)