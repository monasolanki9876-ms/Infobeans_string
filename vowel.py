message=input("Enter feedback message:")
count=0
vowel="aeiou"
for i in message:
    if i in vowel:
       count+=1
print("Total vowels:",count)    
