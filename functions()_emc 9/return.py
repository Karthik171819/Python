username="karthik"
password=123
username=input("enter user_name to verify: ")
password=int(input("entyer password to verify: "))

def valid(username,password):
    if username==username and password==password:
        return "verified succesfully"
    else:
        return "not matched"

print(valid(username,password))
