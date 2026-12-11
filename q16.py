'''Count total occurrences of a character.
 S = "programming", Char = 'g'
   2
'''

s=input("Enter string:")
ch=input("Enter character:")
count=0
for i in range(len(s)):
    if s[i]==ch:
        count+=1
print("Total occurrence of the word is:",count)        
