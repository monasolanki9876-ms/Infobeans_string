'''
Find the highest frequency character. 
S = "abracadabra" 
a'''

s=input("Enter string:")
new=""
max=0
for i in range(len(s)):
    count=s.count(s[i])
    if count>max:
       max=count
       new+=s[i]
print("Highest frequency character:",new[-1]) 
          
