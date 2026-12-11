'''
Remove all vowels. S = "aeiou XYZ" " XYZ"'''

s=input("Enter string:")
st=""
for i in range(len(s)):
    if s[i]=='a' or s[i]=='e' or s[i]=='i' or s[i]=='o' or s[i]=='u' :
        continue
    st+=s[i] 
print("String without vowels:",st)        
