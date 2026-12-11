'''
Find the first occurrence of a character.
 S = "banana", Char = 'a' 
 1 (index)'''


s=input("Enter string:")
c=input("Enter character:")
for i in range(len(s)):
    if s[i]==c:
        print(i)
        break


s=input("Enter string:")
c=input("Enter character:")
print(s.index(c))    
