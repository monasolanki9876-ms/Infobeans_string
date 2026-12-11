'''
Replace duplicate chars with '$'. S = "hello" "he$lo"'''


s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i] not in st:
        st+=s[i]
    elif s[i] in st:
        st+='$'   
print(st)