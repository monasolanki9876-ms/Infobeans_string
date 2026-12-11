id=input("Enter Employee ID:")
l=len(id)
length=0
e=0
if id[0:3]=="EMP" and l==8 and id[3: ]>='0' and id[3:]<='9':
    e=1
    print("Valid Employee ID")
else:
    print("Invalid Employee ID")    
