import subprocess

username =input("enter username :")
subprocess.run(["useradd" , "-m" , username], check=True)

print("linux user created sucessfully>>>>>>>>>>>>>>>")
