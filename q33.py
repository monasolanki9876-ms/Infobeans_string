'''
Find the longest word. 
S = "find the longest word" 
"longest'''

s=input("Enter string:")
sp=s.split()
max=0
l=[]
for i in range(len(sp)):
    if len(sp[i])>max:
        max=len(sp[i])
        l.append(sp[i])
print("Longest word:",l[-1])                