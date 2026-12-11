'''
Merge two strings alternatively. S1 = "ABC", S2 = "def" "AdBeCf'''


s1=input("Enter string 1:")
s2=input("Enter string 2:")
st=""
j=0
for i in range(len(s1+s2)):
    if i%2==0:
        st+=s1[j]    
    else:
        st+=s2[j]
        j+=1
print("Merge two strings alternatively:",st)          

