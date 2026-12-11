no=input("Enter Vehicle Number:")
alpha=0
digit=0
if no[0:2]>='A' and no[0:2]<='Z' or  no[0:2]>='a' and no[0:2]<='z':
    alpha=1   
if no[2:4]>='0' and no[2:4]<='9':
    digit=1    
if len(no)==10 and alpha==1 and digit==1:
    print("Valid Vehicle Number")    
else:
    print("Invalid Vehicle Number")        