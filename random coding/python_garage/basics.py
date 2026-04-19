import random

issues = ["Battery Dead", "Flat Tire", "Spark Plug Loose"]

while True:
    user_command = input("Enter 'diagnose' to diagnose the car and 'q' to quit.")
    if user_command == 'q':
        break
    else:
        choice = random.choice(issues)
        print(choice)
        
print("The Garage is Closed.")