'''
Reverse only consonants. S = "apple" "eplpa"'''


s=input("Enter string:")
cons=""
for i in range(len(s)):
    if s[i]!='a' and  s[i]!='e' and s[i]!='i' and s[i]!='o' and s[i]!='u' :
        cons+=s[i]
rev=""        
for i in range(len(cons)-1,-1,-1):
    rev+=cons[i]
st=""
j=0
for i in range(len(s)):
    if s[i]!='a' and s[i]!='e' and s[i]!='i' and s[i]!='o' and s[i]!='u':
        st+=rev[j]
        j+=1
    else:
        st+=s[i]   
print(st)        
        

