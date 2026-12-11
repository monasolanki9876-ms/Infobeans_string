'''Remove all digits. S = "a1b2c3" "abc"'''


s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i].isdigit():
        continue
    st+=s[i]
print(st)    