print(7+3)
print(10-5)
print(5*3)
print(10/3)

price = 99
price = 100
print(price)

message = input("Enter your message: ")
print(f"You entered: {message}")

variable = 5/2
print(type(variable))

print(3+5)
print("Iron " + "Man")

a = "Basket"
b = "Ball"
print(a+b)

city = "Berlin" #stores a string
age = 42 #stores an integer
balance = 830.29 #stores a float
print(type(city))
print(type(age))
print(type(balance))

balance = 234.3

print(type(balance)) #type() function shows the data type of a variable

a = 4
b = 2
c = 4/2 #division always results in a float
print(c)
print(type(c))

birth_year = input()
print(type(birth_year)) #input() function always returns a string

height = int(input("Enter your height in cm: ")) #convert string to integer
print(type(height))

#examples of automatic data type conversion
x = 5 #integer
y = 2 #integer
z = x/y #float (implicit conversion)
print(z)

a = 3 #integer
b = 1.5 #float
c = a + b #float
print(c)

print(14 + "km")

distance = 14
units = "km"

print(str(distance) + units)

5 < 9 #comparison operation, it always results in either True or False3

print(30 < 25)
print(5 < 9)
print(50 < 100)

print(type(5<9)) #boolean data type, named after George Boole
print(type(50 > 100))
print(type(True))
print(type(False))

soil_moisture = 80
soil_moisture = 120
print(soil_moisture < 100) #a comparison operation always results in a boolean

#logical operations are needed form achines to evaluate complex scenarios
print(True and False) #logical operations always output a boolean
print(False and True)
print(True or False)
print(False or True)

heart_rate = 165
peak_rate = heart_rate > 160
print(peak_rate)

#there are 3 techniques in controling the flow of instructions
#sequencing, iteration, and selection
#sequencing is just how python reads the code, from top to bottom
#iteration is about executing an instruction repeatedly, it's commonly represented as a loop
#selection specifices when to follow each path

#an algorithm is a set of step-by-step intrusction to complete a task

#loop using i as internal variable
for i in range(3):
    print(i)
    
print("--") #separator

#loop using "something" as internal variable
for something in range(3):
    print(something)
    
for i in range(3):
  print("Hello")
  
#you can implement iteration into your programs with the for loop
#the initial loop statement must be followed by a colon (:) symbol
#the  code that gets repeated must be indented (usually 4 spaces or a tab)

#while loops are powerful becauswe they can be used even when you don't know how many iterations will be needed
#while loops repeat code whilst a condition holds true.

seats = 500 #initial number of seats available
while seats > 0: #seat available? 
    print("Sell ticket") #ticket sold
    seats = seats - 1 #number of seats updated
    if seats == 0: #check if seats are sold out
        print("Sold out")  #notify sold out
        
print(5 == 5) #equality operator
print(5 != 7) #inequality operator
print(3 >= 2) #greater than or equal to operator
print(4 <= 4) #less than or equal to operator

password = "SecretWord"
guess = input()
while guess != password:
    guess = input("Wrong password, try again: ")
    
for box in range (50):
    print("Package A")
    print("Task Complete")
    
#conditional statements or if-else statements are used to select which path to follow based on certain conditions

age = 30
if age >= 18:
  print("Regular price")
else:
  print("Discount")
print("Proceed to payment")