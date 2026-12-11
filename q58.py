'''
Rotate characters left by 2 positions. S = "abcde" "cdeab"'''


s=input("Enter string:")
st=""
for i in range(2):
    s+=(s[i])
for i in range(len(s)):
    if i!=0 and i!=1:
        st+=s[i]
print(st)    