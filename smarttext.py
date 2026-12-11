print("==== Smart Text Processing System ====")
print("1. Reverse Complete String")
print("2. Reverse Every Word")
print("3. Reverse Word Order")
print("4. Exit")
choice=input("Enter your choice:")
match choice:
    case 1:
        enter=input("Enter:")
        total=""
        i=0
        while i<len(enter):
            if enter[i]>='A' and enter[i]<='B' or enter[i]>='a' and enter[i]<='z':
                rev=enter[ : :-1]
            elif enter[i] in "!@#$%^&*":
                pass
            i+=1
        print("Output:",rev)    
            

