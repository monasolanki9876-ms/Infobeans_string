'''
Replace all consonants with '*' (Example suggests replacing non-vowels).
 S = "apple" "ap*le" (or similar output depending on implementation)'''


s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i]!='a' and s[i]!='e' and s[i]!='i' and s[i]!='o' and  s[i]!='u' :
        st+="*" 
    else:
       st+=s[i]
print(st)


        