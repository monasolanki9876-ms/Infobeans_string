'''
Remove occurrences of a word.
 S = "a test b test c", Word = "test", Remove All 
 "a b c"'''

s=input("Enter string:")
sp=s.split()
st=""
word=input("Enter word:")
for i in sp:
    if i==word:
        continue
    st+=i+" "
print("Remaining string:",st)    

        