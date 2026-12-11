detail=input("Enter citizen information:")
result=" "
i=0
while i<len(detail):
    if i==0 or detail[i-1]==" ":
        if detail[i]>='a' and detail[i]<='z':
            result=result+chr(ord(detail[i])-32)
        else:
            result=result+detail[i]
    else:
        result=result+detail[i]
    i+=1                
print("Formatted Information:",result)