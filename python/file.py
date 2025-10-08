x=input("Enter the file name :")
f=open(x,"w+") 
f.write("Name:Gopika Sreevalsan\n")
f.write("Age:21\n")
y=["Address:Rohini Chirayil\n","Date of Birth:28/02/2004\n"]
f.writelines(y)
print(f.writable())
print(f.readable())
f.seek(0)
print(f.read())
f.close()

