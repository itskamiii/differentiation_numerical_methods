while True:
    try:
        celsius = input("Give me the temperature in Celsius: ")
        if celsius.lower() == "exit":
            break
        celsius = float(celsius)
    except ValueError:
        print("Please enter a valid number.")
        continue
    
    fahrenheit = (celsius * 1.8) + 32
    print(f"The Fahrenheit conversion for {celsius} is: {fahrenheit}")

    if celsius <= 0:
        print("It's Freezing!")
    elif celsius >= 30:
        print("It's a hot day!")