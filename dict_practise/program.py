a=int(input("enter a number"))
b=int(input("enter a number"))
ch=input("enter your choise(+,-)")
if(ch=="+"):
    print(a+b)
elif(ch=="-"):
    if(a>=b):
        print(a-b)
    else:
        print(b-a)
else:
    print("invalid choise")

