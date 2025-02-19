import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import pywhatkit
import os

# Optional: Load Azure Theme if available
theme_path = os.path.join(os.getcwd(), "Azure-ttk-theme", "azure.tcl")

window = tk.Tk()
if os.path.exists(theme_path):
    window.tk.call("source", theme_path)
    window.tk.call("set_theme", "light")  # Options: "light" or "dark"
else:
    print("⚠ Azure theme not found! Using default theme.")

window.title("QuickWA - WhatsApp Message Sender")
window.geometry("650x550")
window.configure(bg="#f8f8f8")

# Apply Styles
style = ttk.Style(window)
style.configure('TButton', font=('Segoe UI', 10, 'bold'), padding=8)
style.configure('Rounded.TButton', font=('Segoe UI', 10, 'bold'), padding=8, relief="flat")

# Global Variables
file_path = ""
numbers = []

# Function to Select File
def select_file():
    global file_path
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    file_label.config(text="Selected File: " + file_path)

# Function to Add Number Manually
def add_number():
    number = manual_number_entry.get()
    if number:
        numbers.append(number)
        manual_number_entry.delete(0, tk.END)
        update_number_list()

# Function to Update Number List
def update_number_list():
    number_list.delete(0, tk.END)
    for number in numbers:
        number_list.insert(tk.END, number)

# Function to Format Phone Numbers (Bangladesh Format Example)
def format_number(number):
    if len(number) == 10 and number.isdigit():
        return "+880" + number
    elif len(number) == 11 and number.startswith("0") and number.isdigit():
        return "+880" + number[1:]
    elif len(number) == 13 and number.startswith("+880") and number[1:].isdigit():
        return number
    else:
        return None

# Function to Send Messages via WhatsApp Web
def send_messages():
    message = message_text_area.get("1.0", tk.END).strip()
    if not numbers or not message:
        messagebox.showerror("Error", "Please add numbers and enter a message.")
        return

    success_numbers, failed_numbers, invalid_numbers, not_whatsapp_numbers = [], [], [], []

    for number in numbers:
        formatted_number = format_number(number)

        if formatted_number is None:
            invalid_numbers.append(number)
            continue

        try:
            pywhatkit.sendwhatmsg_instantly(formatted_number, message, tab_close=True)
            success_numbers.append(formatted_number)
        except Exception as e:
            failed_numbers.append(formatted_number)
            if "invalid parameter" in str(e).lower() or "no whatsapp" in str(e).lower():
                not_whatsapp_numbers.append(formatted_number)

    summary = f"📢 Message Sending Completed\n\n"
    summary += f"✅ Successful Sends: {len(success_numbers)}\n"
    summary += f"❌ Failed Sends: {len(failed_numbers)}\n"
    summary += f"⚠ Invalid Numbers: {len(invalid_numbers)}\n"

    messagebox.showinfo("Result Summary", summary)
    numbers.clear()
    update_number_list()

# Function to Load Numbers from File
def load_numbers_from_file():
    global numbers
    if file_path:
        try:
            with open(file_path, 'r') as file:
                for line in file:
                    number = line.strip()
                    if number:
                        numbers.append(number)
            update_number_list()
        except FileNotFoundError:
            messagebox.showerror("Error", "File not found.")

# GUI Layout
row_num = 0

# File Selection Button
select_button = ttk.Button(window, text="📁 Select Number File", command=select_file, style="Rounded.TButton")
select_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
file_label = ttk.Label(window, text="No file selected", font=('Segoe UI', 9), background="#f8f8f8")
file_label.grid(row=row_num, column=1, padx=10, pady=10, sticky="w")
row_num += 1

# Load Numbers Button
load_button = ttk.Button(window, text="📂 Load Numbers", command=load_numbers_from_file, style="Rounded.TButton")
load_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
row_num += 1

# Manual Number Entry
manual_number_label = ttk.Label(window, text="📞 Enter Number:", font=('Segoe UI', 10), background="#f8f8f8")
manual_number_label.grid(row=row_num, column=0, padx=10, pady=5, sticky="w")
manual_number_entry = ttk.Entry(window, width=30)
manual_number_entry.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
row_num += 1

# Add Number Button
add_button = ttk.Button(window, text="➕ Add Number", command=add_number, style="Rounded.TButton")
add_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
row_num += 1

# Numbers Listbox
number_list_label = ttk.Label(window, text="📋 Numbers List:", font=('Segoe UI', 10), background="#f8f8f8")
number_list_label.grid(row=row_num, column=0, padx=10, pady=5, sticky="w")
number_list = tk.Listbox(window, width=50, height=5, bg="white")
number_list.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
row_num += 1

# Message Entry (ScrolledText)
message_label = ttk.Label(window, text="💬 Enter Message:", font=('Segoe UI', 10), background="#f8f8f8")
message_label.grid(row=row_num, column=0, padx=10, pady=5, sticky="w")
message_text_area = scrolledtext.ScrolledText(window, width=50, height=10, bg="lightyellow")
message_text_area.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
row_num += 1

# Send Messages Button
send_button = ttk.Button(window, text="🚀 Send Messages", command=send_messages, style="Rounded.TButton")
send_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
row_num += 1

# Set Column Weight for Responsiveness
window.columnconfigure(1, weight=1)

# Run the GUI Application
window.mainloop()
