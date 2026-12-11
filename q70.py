'''
Compare the number of times 'the' and 'is' appear.
 S = "the cat is on the mat" the: 2, is: 1 (theis)'''


s=input("Enter string:")
sp=s.split()
the=0
iss=0
for i in range(len(sp)):
    if sp[i]=='the':
        the+=1
    elif sp[i]=='is':
        iss+=1
print("the:",the,"is:",iss)            