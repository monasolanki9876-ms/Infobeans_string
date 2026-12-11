n=input("Enter contact number:")
count=0
i=0
while i<len(n):
    ch=n[i]
    if ch>='0' and ch<='9':
        count+=1
    i+=1    
print("Total digits:",count)                