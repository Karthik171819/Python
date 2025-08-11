print("marks should be enter within 100")
sub1=int(input("enter subject-1 marks "))
sub2=int(input("enter subject-2 marks "))
sub3=int(input("enter subject-3 marks "))
sub4=int(input("enter subject-4 marks "))
sub5=int(input("enter subject-5 marks "))
total=sub1+sub2+sub3+sub4+sub5
print(total,"Total Marks")
avg=total/5
print(avg,"Average Marks")
if(avg<35):
    print("Additional class required ")
else:
    print("your too good ")
