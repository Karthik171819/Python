def findpassorfail(num):
    if num<35:
        print("failed better luck next time")
    else:
        if num>35 and num<=100:
            print("pass eligible candidate to promote")
        else:
            print("marks out of valid range")
            
findpassorfail(num=int(input("enter the obtain marks out of 100 to know the result of candidate")))
