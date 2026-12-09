ip_address = {"10.0.0.1","10.0.0.2","10.0.0.1","10.0.0.2","10.0.0.1","10.0.0.2"}
print(ip_address)

#to add any value
ip_address.add("10.0.0.3")
print(ip_address)

# to remove any value
ip_address.remove("10.0.0.1")
print(ip_address)

# to remove without error if any file not exist in so this command not getting error 
#when value present discard  value and run and when value doesnt present then  this not getting error run command
ip_address.discard("10.0.0.4")
print(ip_address)
