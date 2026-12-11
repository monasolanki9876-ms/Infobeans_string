'''
Reverse words without split(). S = "a b c" "c b a"'''


s=input("Enter string:")
st="" 
i=len(s)-1
while i>=0:
    st+=s[i]
    i-=1
print("Reverse word:",st)    