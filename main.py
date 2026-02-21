import pywhatkit as kit
import time
import csv
import pyautogui

# Configuration
MESSAGE = "السلام عليكم ورحمة الله، نحيطكم علما بأنه تم تأجيل حملة التبرع بالدم حتى اشعار اخر، شاكرين تعاونكم"

DELAY_BETWEEN_MESSAGES = 10  # seconds between each message (recommended: 30-60) to avoid blocking the account
PHONE_FILE = "phone_numbers.txt"  # or "phone_numbers.csv"
WAIT_TIME = 25  # Increased wait time for WhatsApp Web to load (in seconds)

def read_phone_numbers_txt(filename):
    """Read phone numbers from a text file (one number per line)"""
    with open(filename, 'r', encoding='utf-8') as f:
        # Remove whitespace and empty lines
        numbers = [line.strip() for line in f if line.strip()]
    return numbers

def read_phone_numbers_csv(filename):
    """Read phone numbers from CSV file (assumes numbers in first column)"""
    numbers = []
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader, None)  # Skip header if exists
        for row in reader:
            if row:  # Skip empty rows
                numbers.append(row[0].strip())
    return numbers

def send_whatsapp_messages(phone_numbers, message):
    """Send WhatsApp messages to a list of phone numbers"""
    total = len(phone_numbers)
    
    print(f"Starting to send messages to {total} contacts...")
    print(f"Delay between messages: {DELAY_BETWEEN_MESSAGES} seconds")
    print(f"Wait time for page load: {WAIT_TIME} seconds")
    print("\nIMPORTANT: WhatsApp Web will open automatically.")
    print("Make sure you're logged in by scanning the QR code if needed.")
    print("DO NOT move your mouse or type while script is running!\n")
    
    time.sleep(3)  # Give user time to read instructions
    
    for i, phone in enumerate(phone_numbers, 1):
        try:
            # Ensure phone number has country code
            if not phone.startswith('+'):
                phone = '+966' + phone  # Saudi Arabia country code - adjust if needed
            
            print(f"[{i}/{total}] Sending to {phone}...")
            
            # Send message with longer wait time and keep tab open temporarily
            kit.sendwhatmsg_instantly(
                phone_no=phone,
                message=message,
                wait_time=WAIT_TIME,
                tab_close=False  # Keep tab open to verify sending
            )
            
            # Additional wait to ensure message is sent
            print("Waiting for message to send...")
            time.sleep(5)
            
            # Close the tab manually using keyboard shortcut
            pyautogui.hotkey('ctrl', 'w')  # Use 'command' instead of 'ctrl' on Mac
            
            print(f"✓ Message sent to {phone}")
            
            # Wait before sending next message (except for the last one)
            if i < total:
                print(f"Waiting {DELAY_BETWEEN_MESSAGES} seconds before next message...\n")
                time.sleep(DELAY_BETWEEN_MESSAGES)
                
        except Exception as e:
            print(f"✗ Error sending to {phone}: {str(e)}")
            print("Continuing to next contact...\n")
            # Try to close any stuck tabs
            try:
                pyautogui.hotkey('ctrl', 'w')
            except:
                pass
            continue
    
    print(f"\nCompleted! Attempted to send {total} messages.")

if __name__ == "__main__":
    print("WhatsApp Bulk Sender")
    print("=" * 50)
    
    # Read phone numbers (choose based on your file type)
    try:
        if PHONE_FILE.endswith('.csv'):
            phone_numbers = read_phone_numbers_csv(PHONE_FILE)
        else:
            phone_numbers = read_phone_numbers_txt(PHONE_FILE)
        
        print(f"Loaded {len(phone_numbers)} phone numbers from {PHONE_FILE}\n")
        
        # Show first few numbers for confirmation
        print("First few numbers:")
        for num in phone_numbers[:3]:
            print(f"  - {num}")
        if len(phone_numbers) > 3:
            print(f"  ... and {len(phone_numbers) - 3} more\n")
        
        # Confirm before sending
        response = input("Ready to send? (yes/no): ")
        if response.lower() in ['yes', 'y']:
            print("\n⚠️  IMPORTANT: Do NOT touch mouse or keyboard while running!")
            time.sleep(2)
            send_whatsapp_messages(phone_numbers, MESSAGE)
        else:
            print("Cancelled.")
            
    except FileNotFoundError:
        print(f"Error: {PHONE_FILE} not found!")
        print("Create a file with phone numbers (one per line) and try again.")