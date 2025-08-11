dict={
    "key":"value_pair",
    "name":"karthik",
    "age":21,
    "address":"banglore",
    "employees":[1,"vikram",2,"karthik"]
    
    }
#print(dict.keys())
#print(dict.values())
#dict["age"]=22 #modifying this is also update 
#print(dict)
dict["color"]="blue" #adding
print(dict)

#update
dict.update({'address':"banglore jc nagar "})
print(dict)

print(dict.get("sudeep","not found")) # here im doing safe access like a pro if u dont know they think you are a noob
dict["employees"].append("mahesh")
print(dict)

dict.clear()
print("cleared dictionary",dict) #it will delete the all elements i dictionary and kept blank

