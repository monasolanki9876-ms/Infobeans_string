'''
Search all occurrences of a character. S = "banana", Char='a' 1, 3, 5 (indices)'''


s=input("Enter string:")
ch=input("Enter character:")
l=[]
for i in range(len(s)):
    if s[i]==ch:
        l.append(i)
print("All occurrence of a character at indices:",l)        

