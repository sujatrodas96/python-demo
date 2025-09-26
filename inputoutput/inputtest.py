str=input("Enter a number A: ")
num=int(str)
str=input("Enter a Number B: ")
numb=int(str)
D=num+numb
print("The sum of A and B is:", D)

if(num>numb):
    print("A is greater than B")
elif(num==numb):
    print("A is equal to B")
else:
    print("A is smaller than B")
#print("The number is:", num)