pswd=input("Enter password:")
upper=0
digit=0
num=0
special=0
space=0
if pswd[0]>='A' and pswd[0]<='Z':
    upper=1
if pswd[-1]>='0' and pswd[-1]<='9':
    digit=1     
i=0
while i<len(pswd):
    ch=pswd[i]
    if ch>='0' and ch<='9':
        num+=1    
    elif ch==' ':
        space=1    
    elif ch=='@' or ch=='#' or ch=='$' or ch=='%' or ch=='&' or ch=='*':
        special=1   
    i+=1
if len(pswd)>=8 and len(pswd)<=15 and num>=2 and upper==1 and digit==1 and space==0 and special==1:
    print("Secure password")
else:
    print("Invalid password")          
