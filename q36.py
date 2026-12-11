'''
Reverse order of words. S = "one two three" "three two one"'''


s=input("Enter string:")
sp=s.split()
st=""
i=len(sp)-1
while i>=0:
      st+=sp[i]+" "
      i-=1
print("Reverse order of words:",st)      
