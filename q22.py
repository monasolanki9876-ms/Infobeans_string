'''
Find the last repeating character.
 S = "abracadabra" 
 r'''

s=input("Enter string:")
new=""
for i in range(len(s)):
    if s.count(s[i])==2:
        new+=s[i]
print("Last repeating character:",new[-1])        



s=input("Enter string:")
r=s[: :-1]
for i in r:
    count=0
    for j in r:
        if i==j:
            count+=1
    if count==2:
        print("Last repeating character:",i)
        break   
