name = input("What is your name?: ")
age = int(input("How old are you: "))
heart_rate = int(input("What is your current heart rate?: "))

max_heart_rate = 220 - age
target_limit = max_heart_rate * 0.7
bps = heart_rate / 60

is_peak = heart_rate > target_limit
is_safe = (heart_rate < 200) and is_peak

print(type(target_limit))
print("User" + name + "is in peak zone: " + str(is_peak))
print("User is safe: " + str(is_safe))