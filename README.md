# WhatsApp Bulk Sender (Python)

A simple Python script to send the same WhatsApp message to multiple phone numbers using **WhatsApp Web**.  
It reads phone numbers from a `.txt` or `.csv` file, opens WhatsApp Web for each contact, sends the message, then closes the tab automatically.

> ⚠️ **Important:** This script automates browser actions (keyboard shortcuts). **Do not move your mouse or type while it’s running.**

---

## Features

- Send one message to many contacts via WhatsApp Web
- Supports phone numbers from:
  - `phone_numbers.txt` (one number per line)
  - `phone_numbers.csv` (numbers in the first column)
- Adds a default country code if missing (currently `+966` السعودية)
- Configurable delays to reduce failures
- Continues even if a number fails

---

## Requirements

- Python 3.8+
- Google Chrome (recommended) and an active WhatsApp account
- You must be able to log into **WhatsApp Web** (QR scan)

### Python libraries

Install dependencies:

```bash
pip install pywhatkit pyautogui