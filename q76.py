'''
Find the longest common suffix among strings. Strings = ["baking", "making", "taking"] "king"'''

s=input("Enter string:").split()
rev=[]
for i in s:
    rev.append(i[::-1])
    
word=rev[0]
ans=""
i=0
for ch in word:
    found=True
    for name in rev:
        if i>=len(name) or name[i]!=ch:
            found=False
            break
    i+=1    
    if found:
        ans+=ch
    else:
        break  
print("Longest common suffix:",ans[::-1])  


