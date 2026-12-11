'''
Check if all characters in a string are unique.
 S1 = "abc", S2 = "abca"
   S1: True, S2: False'''


s=input("Enter string:")
new=""
for i in range(len(s)):
    if s[i] not in new:
        new+=s[i]
if len(s)==len(new):
    print("True")  
else:
    print("False")         




s1=input("Enter string 1:")
s2=input("Enter string 2:")
count1=0
for i in s1:
    for j in s1:
        if i==j:
            count1+=1
count2=0        
for i in s2:
    for j in s2:
        if i==j:
            count2+=1

if count1==len(s1) and count2==len(s2):
    print("S1: True, S2: True")   
elif count1==len(s1) and count2!=len(s2): 
    print("S1: True, S2: False")         
elif count1!=len(s1) and count2==len(s2):
    print("S1: False, S2: True")  
elif count1!=len(s1) and count2!=len(s2):
    print("S1: False, S2: False")      