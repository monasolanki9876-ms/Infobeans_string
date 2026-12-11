'''2. Reverse Sentence + Reverse Each Word
Secret Military Communication Decoder
A defense organization stores highly confidential messages in encrypted form.
To decode the message:
1. Reverse the entire sentence.
2. Reverse every individual word.
3. Store the final result back into the original string variable.
You must use the split() method.
Input:
Python is powerful
Output:
lufrewop si nohtyP'''

'''n=input("Enter:")
sen=n[: :-1]
print("Output:",sen)'''


n=input("Enter:")
s=n.split()
result=""
i=len(s)-1
while i>=0:
  word=s[i]
  rev=word[::-1] 
  result=result+rev+" "
  i-=1
print("result:",result)  

    
