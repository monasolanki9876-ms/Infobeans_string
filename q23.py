'''
Print all characters that occur exactly twice. 
S = "aabbcdee" 
b', 'e'''


s=input("Enter string:")
new=""
for i in range(len(s)):
    if s.count(s[i])==2:
        if s[i] not in new:
           new+=s[i]
print("All repeating character:",list(new))



s=input("Entre string:")
l=[]
for i in s:
    count=0
    for j in s:
        if i==j:
            count+=1
    if count==2:
        if i not in l:
         l.append(i)      
          
print("All characters that repeat:",l)