'''
Count vowels and consonants.
 S = "apple" Vowels: 2, Consonants: 3'''

s=input("Enter string:").lower()
vowel=0
cons=0
for i in range(len(s)):
    if s[i]=='a' or s[i]=='e' or s[i]=='i' or s[i]=='o' or s[i]=='u':
          vowel+=1
    elif s[i]>='a' and s[i]<='z':
         cons+=1 
print("Vowels :",vowel,"Consonants:",cons)                             


