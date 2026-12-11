p=input("Enter citizen information:")
result=" "
i=0
while i<len(p):
    if i==0 or p[i-1]==" ":
        if p[i]>='a' and p[i]<='z':
            result=result+chr(ord(p[i])-32)
        else:
            result=result+p[i]
    else:
        result=result+p[i]
    i+=1                
print("Formatted Information:",result)