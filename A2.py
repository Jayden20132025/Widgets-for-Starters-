# Import necessary libraries
from tkinter import *
from datetime import date

# create window
root = Tk()
root.title('Getting started with Widgets')
root.geometry('400x300')

# Add widgets
# Add Label
lbl = Label(text="Hey There!", fg="white", bg="#072F5F", height=1, width=300)

# Add Label for getting name as input from user
# USe Entry Widget to createa text box for user to enter details
name_lbl = Label(text="Full Name", bg="#3895D3")
name_entry = Entry()

# Function to display a Message
def display():
    # Read input given by user
    name = name_entry.get()
    # Declaring aglobal variable
    # to mkae it accessible anywhere in the program
    global message
    message = "Welcome to the Application! \nToday's date is:" 
    greet = "Hello "+name+"\n"
    # Display details in a text box
    # Specify ehere to add the details inside the text box
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

# Add a text Widget to display information/messages
text_box = Text(height=3)

# addbutton and give value of command as the name of the function
# Press button, display function will be called automatically
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg='white')

# Organize all the widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

# Start the UI event loop
root.mainloop()
    