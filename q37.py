'''
Reverse each word. S = "cat dog" "tac god"'''


s=input("Enter string:")
sp=s.split()
st=""
for i in sp:
    j=len(i)-1
    while j>=0:
        st+=i[j]
        j-=1
    st+=" "    
print("Reverse each word:",st)
   



    