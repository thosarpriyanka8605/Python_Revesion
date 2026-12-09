server = {

"name_ec2": "demo_new",
"tier": "t3.micro",
"private_key": "priya1",
"security_group": "default"

}
#print(server)

print("instance-name:", server["name_ec2"])
print("instance-type:", server["tier"])
print("aws-private-key:", server["private_key"])
print("security-group:", server["security_group"])

print("thank you...")
