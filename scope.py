#variable this is
x = 20 #(global variable)

#function
def my_function():
 global x
 x = 40 #(local variable)
# print(x)

my_function()
print(x)
