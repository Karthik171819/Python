a=0
b=1
fib=int(input("enter the fibnocii series number"))
for i in range(fib):
    a,b=b,a+b
    print(a)
