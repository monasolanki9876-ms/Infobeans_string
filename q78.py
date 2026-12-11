'''
Find the longest mirror-image substring at both ends. S = "aabccbaa" "aab"'''

s=input("Enter string:")
rev=s[::-1]
st=""
i=0
while i<len(s):
    if s[i]==rev[i]:
        st+=s[i]
        i+=1    
    else:
        break
print(st)           