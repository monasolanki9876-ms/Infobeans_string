'''
Extract only digits. S = "a1b2c3" "123"'''


s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i].isdigit():
        st+=s[i]
print(st)        