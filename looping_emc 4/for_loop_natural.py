num=int(input("enter the natural numbers"))
print("the first ",num,"natural numbers")
for i in range(1,num+1):
    print(i)

sum=0
for i in range(1,num+1):
    sum=sum+i
print(sum)
