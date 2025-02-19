# QuickWA – WhatsApp Message Sender

**Author:** Zihad Hasan  
**Organization:** As Sunnah Skill Development Institute

QuickWA is a Python-based GUI application built with Tkinter that allows you to send WhatsApp messages via WhatsApp Web using [pywhatkit](https://github.com/Ankit404butcool/pywhatkit). The application supports loading phone numbers from a text file or adding them manually, formatting them appropriately (by default for Bangladesh), and sending messages instantly.

## Features

- **Load Numbers from File:** Easily select and load a text file containing phone numbers.
- **Manual Number Entry:** Add phone numbers directly via the GUI.
- **Automatic Formatting:** Formats numbers to the Bangladesh standard (customize as needed).
- **Send WhatsApp Messages:** Utilizes `pywhatkit` to send messages instantly via WhatsApp Web.
- **Optional Azure Theme:** If available, the application uses the Azure-ttk-theme for an enhanced look.

## Requirements

- Python 3.6 or higher  
- Tkinter (usually bundled with Python; on Linux install `python3-tk`)
- [pywhatkit](https://pypi.org/project/pywhatkit/)

## Installation

### Windows

1. **Install Python 3.6+:**  
   Download from [python.org](https://www.python.org/downloads/). Make sure to check "Add Python to PATH" during installation.

2. **Clone the Repository:**
   ```bash
   git clone https://github.com/Z-root-X/quickwa.git
   cd quickwa
