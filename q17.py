'''
Remove occurrences of a character. 
S = "banana", Char = 'a', Remove All
 "bnn"'''


s=input("Enter string:")
remove=input("Enter Remove element:")
new=""
for i in range(len(s)):
    if s[i]==remove:
        continue
    else:
        new+=(s[i])
print("New string:",new)        