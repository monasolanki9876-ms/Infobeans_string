'''
Count frequency of each vowel. S = "programming" o: 1, a: 1 (e, i, u: 0)'''


s=input("Enter string:")
new=""
st=""
l=[]
for i in s:
   if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
    if i not in st:
     st+=i
     count=0
     for j in s:
        if i==j:
           count+=1
     l.append(count)
for i in range(len(st)):
   print(st[i],":",l[i],end=", ") 