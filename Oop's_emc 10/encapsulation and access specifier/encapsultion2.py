#Private specifier
class company:
    def __init__(self):
        self.__name="google"  #here double underscore what says means that is a private access variable here im hiding the variable

    def comapny(self):  #here we made a public  
        print(self.__name)

c1=company()
c1.comapny() # here im getting output because of private can access inside a their class itself but cant outside of the class
print(c1.__name) # here we cant access the variable due to private specifier or outside of the class

