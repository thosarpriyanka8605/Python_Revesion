dictionary = {

"name": "demo",
"age": 10,
"city": "pune"
}

print(dictionary)

#for check any specific value
print(dictionary["city"])

#add new key pair value in dictonary
dictionary["email"] = "priya@123gmail.com"
print(dictionary)

#for remove any key pair from dictionary
dictionary.pop("age")
print(dictionary)
