r=input("Enter product reviw:")
check=input("Enter character to check:")
count=0
for i in r:
    if i==check:
        count+=1
print("Character",check,"occurs:",count,"times")        

