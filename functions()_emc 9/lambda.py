#add=lambda a,b: a+b
#print(add(2,10))

double=lambda a:a*2
print(double(100))

students=[
    {'name':"karthik", "marks":"100"},
    {'name':"karthi", "marks":"10"},
    {'name':"kart", "marks":"120"}
    ]
students.sort(key= lambda x:x["marks"],reverse=True)
print(students)

