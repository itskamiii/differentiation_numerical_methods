import tkinter as tk
import csv # <--- New Library!

def add_to_database():
    # 1. Get data (Hardcoded for now, but you can add Input boxes later)
    new_product = "Engine Oil"
    new_price = 450
    
    # 2. Open the CSV in "Append" mode
    # newline='' prevents empty blank lines between rows
    with open("data.csv", "a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([new_product, new_price]) # <--- Writes the list to the file
    
    print("Saved to Database!")

# --- GUI SETUP ---
window = tk.Tk()
window.title("Cainta Customs Database")
window.geometry("300x200")

btn = tk.Button(window, text="Add Oil Stock", command=add_to_database)
btn.pack(pady=50)

window.mainloop()