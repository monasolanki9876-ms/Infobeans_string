code=input("Enter registration code:")
letters=""
digits=""
i=0
while i<len(code):
   ch=code[i]
   if ch>='a' and ch<='z' or ch>='A' and ch<='Z':
      if ch not in letters:
         letters+=ch.lower()
   elif ch>='0' and ch<='9':
         digits+=ch
   i+=1
if digits=="":
   print("No Digits Found")
else:
   letters="".join(sorted(letters))
   digits="".join(sorted(digits,reverse=True))        
   print("Result:",letters+digits)