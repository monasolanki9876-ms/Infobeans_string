'''
Count frequency of each character. S = "aabcc" a: 2, b: 1, c: 2'''

s=input("Enter string:")
new=""
st=""
l=[]
for i in s:
   if i not in st:
     st+=i
     count=0
     for j in s:
        if i==j:
           count+=1
     l.append(count)
for i in range(len(st)):
   print(st[i],":",l[i],end=", ")       



