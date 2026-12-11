chat=input("Enter message:")
clean=""
i=0
while i<len(chat):
    if chat[i]!=" ":
        clean+=chat[i]
    else:
        if i>0 and chat[i-1]!=" ":
            clean+=" "
    i+=1
if len(clean)>0 and clean[-1]==" ":
    clean=clean[:-1]

print("Cleaned Message:",clean)            

    