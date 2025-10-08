fnumber =input("Enter the first number :")
snumber=input("Enter the second number :")
method=input("Enter the method (+,-,*,/) :")
x=int(fnumber)
y=int(snumber)
print("_"*50)
if method== "+" :
    print("The result is :" + str(x+y))
elif method== "-" :
    print("The result is :" + str(x-y))
elif method== "*" :
    print("The result is :" + str(x*y))
elif method== "/" :
    print("The result is :" + str(x/y))
print("_"*50)
