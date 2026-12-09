#..........for cpu..........
def check_cpu(cpu):
    cpu = int(input("enter your value :"))
    if cpu > 80:
     print("cpu usage is high")
    else:
      print("cpu usage is normal")

#..........for disk.........
def check_disk(disk):
    disk = int(input("ebter your value :"))
    if disk > 75:
     print("disk usage is high")
    else:
     print("disk usage is normal")

#...........for memory............
def check_memory(memory):
    memory = int(input("enter your value :"))
    if memory > 90:
     print("memory usage is high")
    else:
     print("memory usage is normal")

#.........actualwork...........

#def monitoring(cpu,memory,disk):
 #print("----------server info--------")
check_cpu("cpu")
check_disk("disk")
check_memory("memory")

#monitoring(40, 20, 99)
