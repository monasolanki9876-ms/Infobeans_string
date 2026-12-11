'''
Remove duplicate words. 
S = "the cat and the dog"
 "the cat and dog"'''


s=input("Enter string:")
sp=s.split()
st=""
for i in sp:
    if i not in st:
        st+=i+" "
print("Unique words:",st)        
