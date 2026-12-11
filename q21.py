'''
Find the first non-repeating character.
 S = "aabbcde" 
 c'''


s=input("Enter string:")
new=""
for i in range(len(s)):
    if s.count(s[i])==1:
        new+=s[i]
print("First non-repeating character:",[0])   


s=input("Enter string:")
for i in s:
    count=0
    for j in s:
        if i==j:
            count+=1
    if count==1:
            print("First non-repeating character:",i)  
            break 