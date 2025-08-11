a=int(input("Enter a number1 to calculate "))
b=int(input("Enter a number2 to calculate "))
operation=input("add/sub/mul/div:")
if(operation == "add"):
    print(a+b)
elif(operation == "sub"):
    print(a-b)
elif(operation == "mul"):
    print(a*b)
elif(operation == 'div'):
    print(a/b)
else:
    print("invalid operation")
      
