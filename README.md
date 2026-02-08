# Image Encryption & Decryption Tool (Pixel Manipulation)

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Status](https://img.shields.io/badge/Status-Complete-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A beginner-friendly, command-line tool to encrypt and decrypt images using pixel manipulation techniques. This project demonstrates the basics of cryptography and image processing using Python.

**[View Demo Screenshot](assets/screenshots/demo.png)**

## 🚀 Why Image Encryption Matters
In an era of digital communication, protecting visual data is crucial. While this tool is educational, understanding how pixel values can be mathematically altered to obfuscate information is the first step toward mastering steganography and advanced cryptography.

## 🧠 How It Works
This tool uses a symmetric key (an integer between 0-255) to transform the RGB values of each pixel.
- **Encryption**: Applies a bitwise `XOR` operation between each pixel's color channel and the key.
- **Decryption**: Reapplying the same `XOR` operation with the same key reverses the process, restoring the original image.

**Mathematical Logic:**  
`Original_Pixel XOR Key = Encrypted_Pixel`  
`Encrypted_Pixel XOR Key = Original_Pixel`

## ✨ Features
- **Project Structure**: Organized codebase with clear separation of concerns.
- **Interactive CLI**: Clean, menu-driven interface with ASCII art.
- **Key Validation**: Ensures input integrity (0-255 range).
- **Format Support**: Works with PNG, JPG, JPEG, and preserves Alpha channels (transparency).
- **Auto-Output**: Automatically saves processed images to an `output/` directory.

## 📂 Folder Structure
```
image-encryption-tool/
├── src/
│   ├── __init__.py
│   ├── image_encryptor.py   # Core logic class
├── examples/                # Sample images for testing
│   ├── sample_input.png
├── assets/
│   └── screenshots/
│       └── demo.png         # Project screenshot
├── output/                  # Generated encrypted/decrypted files
├── main.py                  # Entry point (CLI)
├── requirements.txt         # Dependencies
└── README.md                # Documentation
```

## 🛠️ Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/purvik-n/image-encryption-pixel-manipulation.git
   cd image-encryption-pixel-manipulation
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

##  ▶️ How to Run

1. **Start the Application**
   ```bash
   python main.py
   ```

2. **Follow the Menu**
   - Select **Option 1** to Encrypt.
   - Enter the path to your image (e.g., `examples/sample_input.png`).
   - Enter a numeric key (0-255).
   - The encrypted image will be saved in `output/`.

3. **Decrypting**
   - Select **Option 2** to Decrypt.
   - Enter the path to the encrypted image.
   - Enter the **same key** used for encryption.

## 📸 Usage Example
```text
MAIN MENU
1. Encrypt Image
2. Decrypt Image
3. Exit

Select an option (1-3): 1
>>> Enter path to input image: examples/sample_input.png
>>> Enter encryption key (0-255): 123
Processing image...
Success! Image saved to: output/encrypted_sample.png
```

## ⚠️ Ethical Disclaimer
**This project is for educational purposes only.**
The encryption method implemented here (simple XOR/Arithmetic) is not secure against professional cryptanalysis. It is intended to demonstrate the *concept* of encryption, not to protect sensitive data in production environments.

## 🔮 Future Improvements
- [ ] Add Steganography (hiding text inside images).
- [ ] Support for directory batch processing.
- [ ] Graphical User Interface (GUI) with Tkinter or PyQt.
- [ ] Advanced encryption algorithms (AES).

---
*Created by [Purvik N](https://github.com/purvik-n)*
