'''
Find the shortest word.
 S = "find the shortest word" 
 "the"'''


s=input("Enter string:")
sp=s.split()
min=len(sp[0])
l=[]
l.append(sp[0])
for i in range(len(sp)):
    if len(sp[i])<min:
        min=len(sp[i])
        l.append(sp[i])   
print("Shortest word:",l[-1])                