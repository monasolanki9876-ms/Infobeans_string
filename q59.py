'''Rotate characters right by 3 positions. S = "abcde" "cdeab'''


s=input("Enter string:")
st=""
for i in range(-3,0):
    st+=s[i]
print(st)    
for i in range(0,len(s)-3):
        st+=s[i]
print(st)        