com=input("Enter complaint:")
count=1
i=0
while i<len(com):
    ch=com[i]
    if ch==" ":
        count+=1
    i+=1
print("Total words:",count)            

