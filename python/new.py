# from datetime import *
# print("Current date and time:", datetime.now())
# print("or like this :", datetime.now().strftime("%y-%m-%d-%H-%M"))
# print("current year:", date.today().strftime("%y"))

from csv import *
with open("Name.txt","w+") as file :
    reader = reader(file) 
    for i in reader:
        print(i)

