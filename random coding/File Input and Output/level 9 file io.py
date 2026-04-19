vehicle_name = input("What is your vehicle's name?: ")
service_done = input("What is the service done on your vehicle?: ")

with open("service_history.txt", "a") as file:
    file.write(f"The vehicle's name is: {vehicle_name}. Service done on the vehicle: {service_done}\n")
    
print("Log saved successfully.")