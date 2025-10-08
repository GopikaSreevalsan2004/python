age=int(input("Enter your age :"))
print("_"*50)
if age >=1 and age <=12 :
    print("you are a child, sorry you can't vote")
    print("_"*50)
elif age >=13 and age <=19 :
    print("you are a teenager,you can vote")
    print("_"*50)
elif age >=20 and age <=40 :
    print("you are an adult,you can vote")
    print("_"*50)
elif age >=41 and age <=60 :
    print("you are an elder,ypu can vote")
    print("_"*50)
elif age >=61 :
    print("you are senior,you can vote")
    print("_"*50)
