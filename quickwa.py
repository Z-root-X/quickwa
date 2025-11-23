
def format_number(number):
    if len(number) == 10 and number.isdigit() and not number.startswith("0"):
        return "+880" + number
    elif len(number) == 11 and number.startswith("0") and number.isdigit():
        return "+880" + number[1:]
    elif len(number) == 14 and number.startswith("+880") and number[1:].isdigit():
        return number
    else:
        return None

def main():
    import tkinter as tk
    from tkinter import filedialog, messagebox, scrolledtext, ttk
    import pywhatkit
    import os

    theme_path = os.path.join(os.getcwd(), "Azure-ttk-theme", "azure.tcl")

    window = tk.Tk()
    if os.path.exists(theme_path):
        window.tk.call("source", theme_path)
        window.tk.call("set_theme", "light")
    else:
        print("⚠ Azure theme not found! Using default theme.")

    window.title("QuickWA - WhatsApp Message Sender")
    window.geometry("650x550")
    window.configure(bg="#f8f8f8")

    style = ttk.Style(window)
    style.configure('TButton', font=('Segoe UI', 10, 'bold'), padding=8)
    style.configure('Rounded.TButton', font=('Segoe UI', 10, 'bold'), padding=8, relief="flat")

    file_path = ""
    numbers = []

    def select_file():
        nonlocal file_path
        file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        file_label.config(text="Selected File: " + file_path)

    def add_number():
        number = manual_number_entry.get()
        if number:
            numbers.append(number)
            manual_number_entry.delete(0, tk.END)
            update_number_list()

    def update_number_list():
        number_list.delete(0, tk.END)
        for number in numbers:
            number_list.insert(tk.END, number)

    def send_messages():
        message = message_text_area.get("1.0", tk.END).strip()
        if not numbers or not message:
            messagebox.showerror("Error", "Please add numbers and enter a message.")
            return

        success_numbers, failed_numbers, invalid_numbers, not_whatsapp_numbers = [], [], [], []
        error_logs = []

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
                error_logs.append(f"Failed to send to {formatted_number}: {e}")
                if "invalid parameter" in str(e).lower() or "no whatsapp" in str(e).lower():
                    not_whatsapp_numbers.append(formatted_number)

        summary = f"📢 Message Sending Completed\n\n"
        summary += f"✅ Successful Sends: {len(success_numbers)}\n"
        summary += f"❌ Failed Sends: {len(failed_numbers)}\n"
        summary += f"⚠ Invalid Numbers: {len(invalid_numbers)}\n"

        if error_logs:
            summary += "\n\nLogs:\n" + "\n".join(error_logs)

        messagebox.showinfo("Result Summary", summary)
        numbers.clear()
        update_number_list()

    def load_numbers_from_file():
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

    row_num = 0

    select_button = ttk.Button(window, text="📁 Select Number File", command=select_file, style="Rounded.TButton")
    select_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
    file_label = ttk.Label(window, text="No file selected", font=('Segoe UI', 9), background="#f8f8f8")
    file_label.grid(row=row_num, column=1, padx=10, pady=10, sticky="w")
    row_num += 1

    load_button = ttk.Button(window, text="📂 Load Numbers", command=load_numbers_from_file, style="Rounded.TButton")
    load_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
    row_num += 1

    manual_number_label = ttk.Label(window, text="📞 Enter Number:", font=('Segoe UI', 10), background="#f8f8f8")
    manual_number_label.grid(row=row_num, column=0, padx=10, pady=5, sticky="w")
    manual_number_entry = ttk.Entry(window, width=30)
    manual_number_entry.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
    row_num += 1

    add_button = ttk.Button(window, text="➕ Add Number", command=add_number, style="Rounded.TButton")
    add_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
    row_num += 1

    number_list_label = ttk.Label(window, text="📋 Numbers List:", font=('Segoe UI', 10), background="#f8f8f8")
    number_list_label.grid(row=row_num, column=0, padx=10, pady=5, sticky="w")
    number_list = tk.Listbox(window, width=50, height=5, bg="white")
    number_list.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
    row_num += 1

    message_label = ttk.Label(window, text="💬 Enter Message:", font=('Segoe UI', 10), background="#f8f8f8")
    message_label.grid(row=row_num, column=0, padx=10, pady=5, sticky="w")
    message_text_area = scrolledtext.ScrolledText(window, width=50, height=10, bg="lightyellow")
    message_text_area.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
    row_num += 1

    send_button = ttk.Button(window, text="🚀 Send Messages", command=send_messages, style="Rounded.TButton")
    send_button.grid(row=row_num, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
    row_num += 1

    window.columnconfigure(1, weight=1)

    window.mainloop()

if __name__ == "__main__":
    main()
