"""
data = {
    "name":"Uttam",
    "age":20
}

print(data["age"])

key = lambda x : x.get("age") # x -> data

@app.get("/welcome") # query parameter
def welcome(name :str):
    return f"Welcome to fast api bootcamp this is a path function{name}"


print(key(data))

# "/sort?sort_by = age,height,bmi,weight"

"""
#1.Backend basic
#2.Get
#3.Path and query
#4.Pydantic - data validation
#5.Post
#6.Put
#7.Delete
#8.CRUD
"""
"""

academic_record = {
    "10th":85,
    "2th":77,
    "1st year":78.8
}