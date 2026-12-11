'''
Count frequency of each word. 
S = "apple banana apple" apple: 2, banana: 1'''


s=input("Enter string:")
sp=s.split()
st=" "+""
for i in range(len(sp)):
    c=sp.count(sp[i])   
    c=str(c)
    if " "+sp[i]+":" not in st:
        st+=sp[i]+":"+c+" "
print("Frequency of each word:",st)
