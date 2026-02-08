import os
import sys
from src.image_encryptor import ImageEncryptor

# Constants
OUTPUT_DIR = "output"

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Prints a professional ASCII banner."""
    banner = """
    ██████╗ ██╗██╗  ██╗███████╗██╗     
    ██╔══██╗██║╚██╗██╔╝██╔════╝██║     
    ██████╔╝██║ ╚███╔╝ █████╗  ██║     
    ██╔═══╝ ██║ ██╔██╗ ██╔══╝  ██║     
    ██║     ██║██╔╝ ██╗███████╗███████╗
    ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝
    IMAGE ENCRYPTION & DECRYPTION TOOL
    ----------------------------------
    SECURE • SIMPLE • PIXEL-BASED
    """
    print(banner)

def get_valid_key():
    """Prompts user for a valid integer key (0-255)."""
    while True:
        try:
            key_input = input("Enter encryption key (0-255): ")
            key = int(key_input)
            if 0 <= key <= 255:
                return key
            else:
                print("Error: Key must be between 0 and 255.")
        except ValueError:
            print("Error: Invalid input. Please enter a number.")

def get_file_path(prompt_text):
    """Prompts user for a file path and validates existence."""
    while True:
        path = input(prompt_text).strip()
        # Remove quotes if user dragged and dropped file
        if path.startswith('"') and path.endswith('"'):
            path = path[1:-1]
        
        if os.path.exists(path):
            return path
        else:
            print("Error: File not found. Please try again.")

def main():
    """Main application loop."""
    encryptor = ImageEncryptor()
    
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    while True:
        clear_screen()
        print_banner()
        print("\nMAIN MENU")
        print("1. Encrypt Image")
        print("2. Decrypt Image")
        print("3. Exit")
        
        choice = input("\nSelect an option (1-3): ")

        if choice == '1':
            print("\n--- ENCRYPT IMAGE ---")
            input_path = get_file_path("Enter path to input image: ")
            key = get_valid_key()
            
            filename = os.path.basename(input_path)
            output_path = os.path.join(OUTPUT_DIR, f"encrypted_{filename}")
            
            try:
                encryptor.encrypt(input_path, key, output_path)
                input("\nPress Enter to continue...")
            except Exception as e:
                print(f"An error occurred: {e}")
                input("\nPress Enter to return to menu...")

        elif choice == '2':
            print("\n--- DECRYPT IMAGE ---")
            input_path = get_file_path("Enter path to encrypted image: ")
            key = get_valid_key()
            
            filename = os.path.basename(input_path)
            # Handle naming to avoid 'decrypted_encrypted_' if possible, or just prepend
            output_path = os.path.join(OUTPUT_DIR, f"decrypted_{filename}")
            
            try:
                encryptor.decrypt(input_path, key, output_path)
                input("\nPress Enter to continue...")
            except Exception as e:
                print(f"An error occurred: {e}")
                input("\nPress Enter to return to menu...")

        elif choice == '3':
            print("\nExiting... Stay secure!")
            sys.exit()

        else:
            print("Invalid choice. Please try again.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Exiting...")
        sys.exit()
