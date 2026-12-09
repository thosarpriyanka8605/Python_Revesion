#this is coma separated values(csv)
import csv

#as like dictionary but is a set 
data = [
   ["name", "age", "city"],
   ["priya", 27, "chakan"],
   ["priya2", 28, "chakan"],
   ["akanshka", 21, "chakan"],
   ["chaitanya", 29, "PCMC"]
]

with open("demo.new.text", "w", newline="") as file:
   writer = csv.writer(file)
   writer.writerows(data)

print("data written sucessfully")
