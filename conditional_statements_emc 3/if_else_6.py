salary=int(input("enter your salary "))
age=int(input("enter your age "))
phone=int(input("contact number "))
if(salary>=20000 or age<=25):
    loan=int(input("enter require amount of loan "))
    if(loan>=50000):
        print("youre maximum loan amount is reached ")
    else:
        print("Youre eligible to loan shortly we cantact you ")
    
else:
    print("you are not eligible for loan ")


