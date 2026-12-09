name,age,city
priya,27,chakan
priya2,28,chakan
akanshka,21,chakan
chaitanya,29,PCMC
root@ip-172-31-13-33:~# cat devscope.py 
#create variable(server_status is global)
server_status = "terminated"

#function
def server():
 global server_status

 server_status = "ruuning"  #loical variable

server()
print(server_status)


##use in mannaging configuratioon variable and application state inautomation steps
