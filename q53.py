'''
Remove punctuation. S = "Hello, world!" "Hello world"'''


s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i].isalpha() or s[i].isdigit() or s[i]==" ":
        st+=s[i]
print(st)    




import string
s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i] not in string.punctuation:
        st+=s[i]
print(st)  
