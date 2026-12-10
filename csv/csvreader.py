import csv 

with open("demo.csv" , "r")as file:
  reader = csv.reader(file) 

  for i in reader:
    print(i) 
