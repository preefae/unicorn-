num1=int(input("enter the number:"))
num2=int(input("enter another number:"))
result=num1+num2
print("the sum is:",result)

num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))
if num1>num2 and num1>num3:
    print(num1,"is greatest")
elif num2>num1 and num2>num3:
    print(num2, "is greatest")
else:
    print(num3,"is the greatest number among all")

for i in range(0,11):
    print(i)