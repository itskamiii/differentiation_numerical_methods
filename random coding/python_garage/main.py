with open("maintenance_log.txt", "w") as f:
    f.write("VS Code Setup Succesfull!\n")
    f.write("Aerox V2: Ready for Level 6.")

print("Check your sidebar! Do you see 'maintenance_log.txt'?")

with open("maintenance_log.txt", "a") as f:
    service = input("What service did you do? ")
    f.write(f"\n- {service}")

print("Entry added to Log!")