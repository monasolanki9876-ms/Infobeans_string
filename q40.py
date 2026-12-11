'''
Search all occurrences of a word. S = "a b a b", Word='b'
 2, 6 (start indices)'''


s=input("Enter string:")
ch=input("Enter character:")
l=[]
for i in range(len(s)):
    if s[i]==ch:
        l.append(i)
print("All occurrence of a character at indices:",l) 