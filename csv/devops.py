import csv

server = [
   ["server", "ip", "environment"],
   ["appserver", "120.89.21.12", "production"],
   ["testserver", "123.334.43.22", "testing"],
   ["devserver", "432.65.20.10", "Devlopment"]
]

with open("serverinfo.csv", "w", newline="") as file:
   writer = csv.writer(file)
   writer.writerows(server)

print("/nserver information:")

with open("serverinfo.csv", "r") as file:
   reader = csv.reader(file)

   for row in reader:
     print(row)
