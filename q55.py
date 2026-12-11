'''
Reverse only vowels. S = "hello" "holle"'''


s=input("Enter string:")
vowel=""
for i in range(len(s)):
    if s[i]=='a' or s[i]=='e' or s[i]=='i' or s[i]=='o' or s[i]=='u' :
        vowel+=s[i]
rev=""
for i in range(len(vowel)-1,-1,-1):
            rev+=vowel[i]
st="" 
j=0        
for i in range(len(s)):
    if s[i]=='a' or s[i]=='e' or s[i]=='i' or s[i]=='o' or s[i]=='u':
           st+=rev[j]
           j+=1
    else:
          st+=s[i]       
print(st)        




