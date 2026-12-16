import json

data = {
   "name":"seema"
}

json.dump(data,file)

json.load(file)
print("Name:",data["name"])
