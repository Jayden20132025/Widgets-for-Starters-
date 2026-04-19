# Import tkinter library
import tkinter as tk

# Create main window
window = tk.Tk()

# Set window title
window.title("Getting Started with Widgets")

# Set window size (width = 400, height = 300)
window.geometry("400x300")

# -------------------------------
# Function to calculate product
# -------------------------------
def calculate_product():
    # Get numbers from entry boxes
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    
    # Calculate product
    result = num1 * num2
    
    # Clear text box first
    result_box.delete("1.0", tk.END)
    
    # Insert result into text box
    result_box.insert(tk.END, f"Product = {result}")

# -------------------------------
# Label describing the application
# -------------------------------
description = tk.Label(
    window,
    text="Enter two numbers and click button to calculate product",
    bg="lightblue"
)
description.pack(pady=5)

# -------------------------------
# First number label
# -------------------------------
label1 = tk.Label(window, text="Enter First Number:", bg="lightyellow")
label1.pack()

# Entry box for first number
entry1 = tk.Entry(window)
entry1.pack()

# -------------------------------
# Second number label
# -------------------------------
label2 = tk.Label(window, text="Enter Second Number:", bg="lightyellow")
label2.pack()

# Entry box for second number
entry2 = tk.Entry(window)
entry2.pack()

# -------------------------------
# Button to calculate product
# -------------------------------
button = tk.Button(
    window,
    text="Calculate Product",
    command=calculate_product,
    bg="lightgreen"
)
button.pack(pady=10)

# -------------------------------
# Text box to display result
# -------------------------------
result_box = tk.Text(window, height=2, width=25)
result_box.pack()

# Run the window
window.mainloop()