msg=input("Enter compressed message:")
total=""
count=0
i=0
while i<len(msg):
    if msg[i]>='A' and msg[i]<='Z' or msg[i]>='a' and msg[i]<='z':
        letter=msg[i].lower()
        digit=int(msg[i+1])
        total+=letter*digit
        count+=digit
        i+=2
    else:
        i+=1    
print("Expanded message:",total)
print("Total Characters:",count)