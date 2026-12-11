n=input("Enter account no:")
i=0
while i<len(n):
   if n[i]<='9' and n[i]>='0':
        for j in range(0,len(n)-4):
           print("*",end="")
        for i in range(len(n)-4,len(n)):
           print(n[i],end="")
   else:
    print("Only enter Digits")
    break
   i+=1    


   