website=input("Enter website:")
if website[0:4]=="www." and website[-4: ]==".com":
    print("Valid Website")
else:
    print("Invalid Website")