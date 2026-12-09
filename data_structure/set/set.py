#is a  set
colour = {"yellow", "black", "white", "red", 1, 2, 4, 8, 9, 1, "yellow"}
print(colour)

#add new values in set

colour.add("green")
print(colour)

# to remove  any value
colour.remove("white")
print(colour)

#same task but function is different  for remove (without error remove)
colour.discard("white")
print(colour)
