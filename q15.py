'''
Find the last occurrence of a character.
S = "banana", Char = 'a' 
5 (index)'''



s=input("Enter string:")
c=input("Enter character:")
i=len(s)-1
while i>=0:
    if s[i]==c:
        print(i)
        break
    i-=1