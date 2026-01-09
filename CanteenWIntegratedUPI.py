import tkinter
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime
from PIL import Image, ImageTk
from tkinter import IntVar
import qrcode
import os

# Constants for UPI ID and Payee Name
UPI_ID = "8956660280@pthdfc"
PAYEE_NAME = "Aniket Sinha"

burger_price=50
vadapav_price=20
samosa_price=15
poha_price=30
dahi_chat_price=40
kacchi_dabeli_price=50
lassi_price=25
jaljeera_price=15
buttermilk_price=20
cold_coffee_price=50
falooda_price=60
nimbu_paani_price=10

def on_window_close(new_window):
    # This function will be invoked when the window closes
    print("Payment window closed.")
    submit_order()  # Call your additional function here
    new_window.destroy()  # Ensure the window is destroyed


def pay_window(total):
    # Create a new Toplevel window
    new_window = tkinter.Toplevel(window)
    new_window.title("Payment Window")
    new_window.geometry("350x350")  # Set size of the new window

    upi_link = f"upi://pay?pa={UPI_ID}&pn={PAYEE_NAME}&am={total}&cu=INR&tn=Payment for Order"
    # Generate QR code
    qr = qrcode.make(upi_link)

    # Save the QR code image
    current_path = os.getcwd()
    qr_path = os.path.join(current_path, "upi_qr_code.png")
    qr.save(qr_path)

    # Display the QR code image
    img = Image.open(qr_path)
    img.thumbnail((200, 200))  # Resize image
    img_tk = ImageTk.PhotoImage(img)
    
    # Label to display the QR code
    qr_label = tkinter.Label(new_window)
    qr_label.pack(pady=10)
    qr_label.config(image=img_tk)
    qr_label.image = img_tk  # Keep a reference to the image
    # Button to close the payment window
    close_button = tkinter.Button(new_window, text="Close", command=lambda: on_window_close(new_window))
    close_button.pack(pady=10)

    # Override the window close protocol
    new_window.protocol("WM_DELETE_WINDOW", lambda: on_window_close(new_window))

def addMenu():
    pass

def deleteMenu():
    pass

def calculate_total():
    total = 0
    total += burger_qty.get() * burger_price
    total += vadapav_qty.get() * vadapav_price
    total += samosa_qty.get() * samosa_price
    total += poha_qty.get() * poha_price
    total += dahi_chat_qty.get() * dahi_chat_price
    total += kachhi_dabeli_qty.get() * kacchi_dabeli_price
    total += lassi_qty.get() * lassi_price
    total += jaljeera_qty.get() * jaljeera_price
    total += buttermilk_qty.get() * buttermilk_price
    total += cold_coffee_qty.get() * cold_coffee_price
    total += falooda_qty.get() * falooda_price
    total += nimbu_paani_qty.get() * nimbu_paani_price
    return total

# Function to update the total amount displayed
def update_total():
    total = calculate_total()
    total_amount_label.config(text=f"Total Amount: ₹{total}")

def submit_order():
    total = calculate_total()  # Calculate total amount
    receipt_text = "Receipt\n\n"

    if user_choice.get() == "Student":
        # Generate receipt for student
        receipt_text += (
            f"Name: {first_name_entry.get()} {last_name_entry.get()}\n"
            f"Division: {division_combobox.get()}\n"
            f"Roll No: {roll_spinbox.get()}\n\n"
            f"Total Amount: ₹{total} \n"
        )
    elif user_choice.get() == "Teacher":
        # Generate receipt for teacher
        receipt_text += (
            f"Name: {first_name_entry.get()} {last_name_entry.get()}\n"
            f"Teacher ID: {teacher_id_entry.get()}\n"
            f"Subject: {subject_entry.get()}\n\n"
            f"Total Amount: ₹{total} \n"
        )
    if burger_var.get() != 0:
        receipt_text += "Burger: ₹" + str(burger_qty.get() * 50) + "\n"
    if vadapav_var.get() != 0:
        receipt_text += "Vada Pav: ₹" + str(vadapav_qty.get() * 20) + "\n"
    if samosa_var.get() != 0:
        receipt_text += "Samosa: ₹" + str(samosa_qty.get() * 15) + "\n"
    if poha_var.get() != 0:
        receipt_text += "Poha: ₹" + str(poha_qty.get() * 30) + "\n"
    if dahi_chat_var.get() != 0:
        receipt_text += "Dahi Chat: ₹" + str(dahi_chat_qty.get() * 40) + "\n"
    if kachhi_dabeli_var.get() != 0:
        receipt_text += "Kachhi Dabeli: ₹" + str(kachhi_dabeli_qty.get() * 50) + "\n"

    if lassi_var.get() != 0:
        receipt_text += "Lassi: ₹" + str(lassi_qty.get() * 25) + "\n"
    if jaljeera_var.get() != 0:
        receipt_text += "Jaljeera: ₹" + str(jaljeera_qty.get() * 15) + "\n"
    if buttermilk_var.get() != 0:
        receipt_text += "Buttermilk: ₹" + str(buttermilk_qty.get() * 20) + "\n"
    if cold_coffee_var.get() != 0:
        receipt_text += "Cold Coffee: ₹" + str(cold_coffee_qty.get() * 50) + "\n"
    if falooda_var.get() != 0:
        receipt_text += "Falooda: ₹" + str(falooda_qty.get() * 60) + "\n"
    if nimbu_paani_var.get() != 0:
        receipt_text += "Nimbu Paani: ₹" + str(nimbu_paani_qty.get() * 10) + "\n"

    # Save the receipt to a file with UTF-8 encoding
    with open("D:\\GUI Projects\\canteen_receipts.txt", "a", encoding='utf-8') as file:
        file.write(receipt_text + "\n" + "-" * 30 + "\n")  # Append a line separator

    if receipt_var.get() == 1:
        # Show the receipt in a message box
        messagebox.showinfo("Receipt", receipt_text)
    else:
        messagebox.showinfo("Thank you!", "Order submitted successfully!")

    reset_form()

# Function to update the current time
def update_time():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    time_label.config(text=current_time)
    time_label.after(1000, update_time)  # Update every 1 second

# Function to reset the form
def reset_form():
    # Reset all selections and fields
    first_name_entry.delete(0, tkinter.END)
    last_name_entry.delete(0, tkinter.END)
    division_combobox.set('')
    roll_spinbox.delete(0, tkinter.END)
    roll_spinbox.insert(0, '1')

    # Reset all food and drink quantities
    burger_qty.set(0)
    vadapav_qty.set(0)
    samosa_qty.set(0)
    poha_qty.set(0)
    dahi_chat_qty.set(0)
    kachhi_dabeli_qty.set(0)
    lassi_qty.set(0)
    jaljeera_qty.set(0)
    buttermilk_qty.set(0)
    cold_coffee_qty.set(0)
    falooda_qty.set(0)
    nimbu_paani_qty.set(0)
    receipt_var.set(0)

    # Update the total amount display
    update_total()

# Function to show or hide user information fields based on selection
def update_user_info():
    # Clear existing input fields
    for widget in user_info_frame.winfo_children():
        widget.grid_forget()

    # Only keep the profession radio buttons
    select_profession1.grid(row=0, column=0)
    select_profession2.grid(row=0, column=1)

    if user_choice.get() == "Student":
        # Add student input fields
        first_name_label.grid(row=1, column=0)
        last_name_label.grid(row=1, column=1)
        first_name_entry.grid(row=2, column=0)
        last_name_entry.grid(row=2, column=1)
        division.grid(row=3, column=0)
        division_combobox.grid(row=4, column=0)
        roll.grid(row=3, column=1)
        roll_spinbox.grid(row=4, column=1)

    elif user_choice.get() == "Teacher":
        # Add teacher input fields     
        first_name_label.grid(row=1, column=0)
        last_name_label.grid(row=1, column=1) 
        first_name_entry.grid(row=2, column=0)
        last_name_entry.grid(row=2, column=1)  
        teacher_id_label.grid(row=3, column=0)
        teacher_id_entry.grid(row=4, column=0)
        subject_label.grid(row=3, column=1)
        subject_entry.grid(row=4, column=1)

# Main window
window = tkinter.Tk()
window.title("Canteen Booking System")

image_path = r"D:\GUI Projects\pcu.jpg"  # Use a raw string to avoid escape sequences
image = Image.open(image_path)  # Load the image using PIL
photo = ImageTk.PhotoImage(image)  # Convert it to a Tkinter-compatible format

frame = tkinter.Frame(window)
frame.pack(fill="both", expand=True)

# Create a label to hold the background image
background_label = ttk.Label(frame, image=photo)
background_label.image = photo  # Keep a reference to avoid garbage collection
background_label.place(x=0, y=0, relwidth=1, relheight=1)  # Stretch the image to fill the frame

# Saving User Info
user_info_frame = tkinter.LabelFrame(frame, text="User Information")
user_info_frame.grid(row=0, column=0, padx=20, pady=10)

user_choice = tkinter.StringVar(user_info_frame, value="None")  # Default value
select_profession1 = tkinter.Radiobutton(user_info_frame, text="Student", variable=user_choice, value="Student", command=update_user_info)
select_profession1.grid(row=0, column=0)
select_profession2 = tkinter.Radiobutton(user_info_frame, text="Teacher", variable=user_choice, value="Teacher", command=update_user_info)
select_profession2.grid(row=0, column=1)

# Initialize user info labels and entry fields (will be shown based on selection)
first_name_label = tkinter.Label(user_info_frame, text="First Name")
last_name_label = tkinter.Label(user_info_frame, text="Last Name")
division = tkinter.Label(user_info_frame, text="Division")
roll = tkinter.Label(user_info_frame, text="Roll No.")
first_name_entry = tkinter.Entry(user_info_frame)
last_name_entry = tkinter.Entry(user_info_frame)
division_combobox = ttk.Combobox(user_info_frame, values=['A', 'B', 'C', 'D', 'E', 'F','G','H','I', 'J', 'K', 'L'])
roll_spinbox = tkinter.Spinbox(user_info_frame, from_=1, to=80)

teacher_id_label = tkinter.Label(user_info_frame, text="Teacher ID")
teacher_id_entry = tkinter.Entry(user_info_frame)
subject_label = tkinter.Label(user_info_frame, text="Subject")
subject_entry = tkinter.Entry(user_info_frame)

# Food selection frame
food_selection_frame = tkinter.LabelFrame(frame, text="Food Selection")
food_selection_frame.grid(row=1, column=0, padx=20, pady=10)

# Variables for quantities
burger_qty = tkinter.IntVar(value=0)
vadapav_qty = tkinter.IntVar(value=0)
samosa_qty = tkinter.IntVar(value=0)
poha_qty = tkinter.IntVar(value=0)
dahi_chat_qty = tkinter.IntVar(value=0)
kachhi_dabeli_qty = tkinter.IntVar(value=0)

lassi_qty = tkinter.IntVar(value=0)
jaljeera_qty = tkinter.IntVar(value=0)
buttermilk_qty = tkinter.IntVar(value=0)
cold_coffee_qty = tkinter.IntVar(value=0)
falooda_qty = tkinter.IntVar(value=0)
nimbu_paani_qty = tkinter.IntVar(value=0)

# Fast Food Section
fast_food = tkinter.Label(food_selection_frame, text="Select Fast Food")
fast_food.grid(row=0, column=0, columnspan=6)

# Fast Food Checkbuttons with quantity Spinboxes (3 in a row)
# Define IntVar for each food item checkbox
burger_var = IntVar()
vadapav_var = IntVar()
samosa_var = IntVar()
poha_var = IntVar()
dahi_chat_var = IntVar()
kachhi_dabeli_var = IntVar()
lassi_var = IntVar()
jaljeera_var = IntVar()
buttermilk_var = IntVar()
cold_coffee_var = IntVar()
falooda_var = IntVar()
nimbu_paani_var = IntVar()

# Burger section
burger_checkbox = tkinter.Checkbutton(food_selection_frame, text="Burger (₹50)", command=update_total, variable=burger_var)
burger_checkbox.grid(row=1, column=0)
burger_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=burger_qty, command=update_total)
burger_spinbox.grid(row=1, column=1)

# Vada Pav section
vadapav_checkbox = tkinter.Checkbutton(food_selection_frame, text="Vada Pav (₹20)", command=update_total, variable=vadapav_var)
vadapav_checkbox.grid(row=1, column=2)
vadapav_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=vadapav_qty, command=update_total)
vadapav_spinbox.grid(row=1, column=3)

# Samosa section
samosa_checkbox = tkinter.Checkbutton(food_selection_frame, text="Samosa (₹15)", command=update_total, variable=samosa_var)
samosa_checkbox.grid(row=1, column=4)
samosa_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=samosa_qty, command=update_total)
samosa_spinbox.grid(row=1, column=5)

# Snacks Section
snacks = tkinter.Label(food_selection_frame, text="Select Snacks")
snacks.grid(row=2, column=0, columnspan=6)

# Poha section
poha_checkbox = tkinter.Checkbutton(food_selection_frame, text="Poha (₹30)", command=update_total, variable=poha_var)
poha_checkbox.grid(row=3, column=0)
poha_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=poha_qty, command=update_total)
poha_spinbox.grid(row=3, column=1)

# Dahi Chat section
dahi_chat_checkbox = tkinter.Checkbutton(food_selection_frame, text="Dahi Chat (₹40)", command=update_total, variable=dahi_chat_var)
dahi_chat_checkbox.grid(row=3, column=2)
dahi_chat_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=dahi_chat_qty, command=update_total)
dahi_chat_spinbox.grid(row=3, column=3)

# Kachhi Dabeli section
kachhi_dabeli_checkbox = tkinter.Checkbutton(food_selection_frame, text="Kachhi Dabeli (₹50)", command=update_total, variable=kachhi_dabeli_var)
kachhi_dabeli_checkbox.grid(row=3, column=4)
kachhi_dabeli_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=kachhi_dabeli_qty, command=update_total)
kachhi_dabeli_spinbox.grid(row=3, column=5)

# Beverages Section
beverages = tkinter.Label(food_selection_frame, text="Select Beverages")
beverages.grid(row=4, column=0, columnspan=6)

# Lassi section
lassi_checkbox = tkinter.Checkbutton(food_selection_frame, text="Lassi (₹25)", command=update_total, variable=lassi_var)
lassi_checkbox.grid(row=5, column=0)
lassi_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=lassi_qty, command=update_total)
lassi_spinbox.grid(row=5, column=1)

# Jaljeera section
jaljeera_checkbox = tkinter.Checkbutton(food_selection_frame, text="Jaljeera (₹15)", command=update_total, variable=jaljeera_var)
jaljeera_checkbox.grid(row=5, column=2)
jaljeera_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=jaljeera_qty, command=update_total)
jaljeera_spinbox.grid(row=5, column=3)

# Buttermilk section
buttermilk_checkbox = tkinter.Checkbutton(food_selection_frame, text="Buttermilk (₹20)", command=update_total, variable=buttermilk_var)
buttermilk_checkbox.grid(row=5, column=4)
buttermilk_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=buttermilk_qty, command=update_total)
buttermilk_spinbox.grid(row=5, column=5)

# Cold Coffee section
cold_coffee_checkbox = tkinter.Checkbutton(food_selection_frame, text="Cold Coffee (₹50)", command=update_total, variable=cold_coffee_var)
cold_coffee_checkbox.grid(row=6, column=0)
cold_coffee_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=cold_coffee_qty, command=update_total)
cold_coffee_spinbox.grid(row=6, column=1)

# Falooda section
falooda_checkbox = tkinter.Checkbutton(food_selection_frame, text="Falooda (₹60)", command=update_total, variable=falooda_var)
falooda_checkbox.grid(row=6, column=2)
falooda_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=falooda_qty, command=update_total)
falooda_spinbox.grid(row=6, column=3)

# Nimbu Paani section
nimbu_paani_checkbox = tkinter.Checkbutton(food_selection_frame, text="Nimbu Paani (₹10)", command=update_total, variable=nimbu_paani_var)
nimbu_paani_checkbox.grid(row=6, column=4)
nimbu_paani_spinbox = tkinter.Spinbox(food_selection_frame, from_=0, to=10, textvariable=nimbu_paani_qty, command=update_total)
nimbu_paani_spinbox.grid(row=6, column=5)

# Receipt checkbox
receipt_var = tkinter.IntVar(value=0)
receipt_checkbox = tkinter.Checkbutton(frame, text="Generate Receipt", variable=receipt_var)
receipt_checkbox.grid(row=6, column=0, padx=20, pady=5)

# Total Amount Label
total_amount_label = tkinter.Label(frame, text="Total Amount: ₹0")
total_amount_label.grid(row=7, column=0, padx=20, pady=5)

# Submit Button
submit_button = tkinter.Button(frame, text="Submit Order", command=lambda: pay_window(calculate_total()))
submit_button.grid(row=8, column=0, padx=20, pady=20)

def reset_order():
    # Reset all quantities to 0
    vadapav_qty.set(0)
    samosa_qty.set(0)
    poha_qty.set(0)
    dahi_chat_qty.set(0)
    kachhi_dabeli_qty.set(0)
    lassi_qty.set(0)
    jaljeera_qty.set(0)
    buttermilk_qty.set(0)
    cold_coffee_qty.set(0)
    falooda_qty.set(0)
    nimbu_paani_qty.set(0)

    # Uncheck all checkboxes
    vadapav_checkbox.deselect()
    samosa_checkbox.deselect()
    poha_checkbox.deselect()
    dahi_chat_checkbox.deselect()
    kachhi_dabeli_checkbox.deselect()
    lassi_checkbox.deselect()
    jaljeera_checkbox.deselect()
    buttermilk_checkbox.deselect()
    cold_coffee_checkbox.deselect()
    falooda_checkbox.deselect()
    nimbu_paani_checkbox.deselect()

    # Reset total amount label
    total_amount_label.config(text="Total Amount: ₹0")

    # Reset receipt checkbox
    receipt_var.set(0)

# Reset Button
reset_button = tkinter.Button(frame, text="Reset Order", command=reset_order)
reset_button.grid(row=9, column=1, padx=20, pady=10)


def add_picture(image_path, title, row, column):
    image = Image.open(image_path)  # Load the image
    image = image.resize((150, 150))  # Resize the image
    photo = ImageTk.PhotoImage(image)  # Convert image to a Tkinter-compatible format

    # Create a new label frame with the provided title
    picture_frame = tkinter.LabelFrame(frame, text=title)
    picture_frame.image = photo  # Keep a reference to avoid garbage collection

    picture_label = tkinter.Label(picture_frame, image=photo)
    picture_label.image = photo  # Keep a reference to avoid garbage collection

    picture_frame.grid(row=row, column=column, padx=20, pady=10)  # Grid the picture frame
    picture_label.pack()  # Pack the image inside the label frame

    for widget in picture_frame.winfo_children():
        widget.grid_configure(padx=10, pady=5)

# Add the pictures with different titles, rows, and columns
'''image_path1 = r'QR.jpeg'
add_picture(image_path1, "QR Code", 0, 1)

image_path2 = r'beverages.jpg'
add_picture(image_path2, "Beverages", 0, 2) 

image_path3 = r'vadapav.jpg'
add_picture(image_path3, "Fast Food", 1, 1)  

image_path4=r'dosa.jpg'
add_picture(image_path4, "Lunch", 1, 2)'''


# Current Time Label
time_label = tkinter.Label(frame, text="")
time_label.grid(row=9, column=0, padx=20, pady=5)
update_time()  # Start the time update

# Run the application
window.mainloop()
