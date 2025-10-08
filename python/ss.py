try:
    x=int(input("Enter the number"))
    y=int(input("Enter the number"))
    print("divission of two number is : ",x/y)
except ZeroDivisionError :
    print("zero can't be divide")
except Exception as e :
        print("you got an error")
        