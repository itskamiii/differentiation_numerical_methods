import tkinter as tk

def add_customer():
    # Logic to update the number
    current = int(count_label["text"])
    count_label["text"] = str(current + 1)

# 1. The Window
window = tk.Tk()
window.title("Cainta Customs Counter")
window.geometry("300x200")

# 2. The Text
header = tk.Label(window, text="Customers Today", font=("Arial", 16))
header.pack(pady=10)

count_label = tk.Label(window, text="0", font=("Arial", 40, "bold"))
count_label.pack()

# 3. The Button
btn = tk.Button(window, text="Add Customer", command=add_customer, bg="lightblue")
btn.pack(pady=20)

# 4. The Loop (Keeps the window open)
window.mainloop()