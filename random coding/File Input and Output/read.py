with open("service_history.txt", "r") as file:
    print(file.read())
    
    
with open("Wifi Passwords.txt", "a") as file:
    file.write("Ginazilla's 2.4Ghz: Ginazilla!123\n")
    file.write("Lola's 5Ghz: Lolataba!123\n")
    file.write("Admin Login: admin | Lolataba!111")