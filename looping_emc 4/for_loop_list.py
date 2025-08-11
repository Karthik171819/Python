#storing a 10 value inside a list with user input
a=[]
print("enter the 10 values ")
for i in range(5):
    
    num=int(input("enter num" + str(i+1)))
    a.append(num)
print(a)

#just like a sum of addition numbers but here we add in list 
sum=0
for i in a:
    sum=sum+i
print(sum)
            
