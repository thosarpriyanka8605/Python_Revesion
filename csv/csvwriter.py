import csv

data = [
   ["name", "age", "city"],
   ["priya", 28, "ektanagar"],
   ["kanchan", 23, "akole"],
   ["sandip", 34, "sangamner"]
]
with open("demo.csv", "w", newline="")as file:
   writer =csv.writer(file)
   writer.writerows(data)

print("data written sucessfully")
