username  = "Harsh"
password = "Admin"
attempts = 3

while attempts>0:
    userna = input("Enter the username : ")
    userpass = input("Enter the password : ")
    if(userpass==password) and (userna==username):
        print("Access Granted")
        break
    else:
        attempts -= 1
        print(f"Invalid password or username, you have {attempts} chances left")
