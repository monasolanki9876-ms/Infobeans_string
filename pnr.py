pnr=input("Enter PNR:")
p=0
count=0
if pnr[0:3]=="PNR":
    p=1
i=3
while i<len(pnr):
    ch=pnr[i]
    if ch<='9' and ch>='0':
        count+=1
    i+=1
if len(pnr)==12 and p==1 and count==9:
    print("Valid PNR Number")
else:
    print("Invalid PNR Number")    