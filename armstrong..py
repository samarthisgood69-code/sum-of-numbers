n = int(input("enter a number "))
result=0
temp = n
while temp>0:
    digit=temp % 10
    result+=digit**3
    temp//=10
if n == result: 
    print(n,"is an armstrong number")
else:
    print(n,"is not an armstrong number")

