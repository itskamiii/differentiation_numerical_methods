with open("maintenance_log.txt", "r") as f:
    count = 0
    for line in f:
        count += 1
        print(f"Entry {count}:{line.strip()}")