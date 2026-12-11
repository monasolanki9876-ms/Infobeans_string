'''
Find the lowest frequency character. 
S = "aabbcde" 
c', 'd', 'e' (any one or all)'''


s=input("Enter string:")
new=""
for i in range(len(s)):
    if s.count(s[i])==1:
        new+=s[i]
print("Lowest frequency character:",list(new))        