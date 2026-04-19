while True:
    try:
        hours = float(input("How many hours?: "))
        hours = hours * 300
        print(f"Total Cost of Hours: ₱{hours}")
        break
    except ValueError:
        print("Invalid input. Please enter a numeric value for hours.")