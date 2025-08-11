try:
    a=int(input())
    b=int(input())
    c=input()
    print(b/c) #Type error
    #print(d)    #Name Error

except ValueError as e:
    print("value error",e)

#except TypeError as e:
#    print("type error ",e)

except NameError as e:
    print("name error aa",e)

except Exception:
    print("something wrong in your input please check the error exceptions")
