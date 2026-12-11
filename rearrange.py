code1=input("Enter first product code:").lower()
code2=input("Enter second product code:").lower()
if len(code1)==len(code2):
    if sorted(code1)==sorted(code2):
        print("Both Product Codes are Matching")
    else:
        print("Not matching")
else:
    print("Not matching")
    