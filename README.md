# Cryptography Tool

A desktop GUI application for classic cipher algorithms, built with Python and Tkinter.

## Features

- Encryption and Decryption modes
- Cipher selection for:
  - Caesar Cipher
  - Monoalphabetic Cipher
  - Playfair Cipher
  - Vigenere Cipher
  - Autokey Cipher
  - Rail Fence Cipher
  - Row Transposition Cipher
  - DES
- Input validation and error handling
- Copy-to-clipboard support
- Clean UI with modern styling

## Project Structure

- `main.py` - Application entry point
- `cryptography_tool/ui/app.py` - Tkinter UI code
- `cryptography_tool/algorithms/` - Algorithm implementations

## Run the Application

1. Open a terminal in the project root:
   ```bash
   cd /home/ahmed-ramadan/Desktop/project
   ```
2. Run the app:
   ```bash
   python3 main.py
   ```

## How It Works

- **Space Handling**: Spaces are automatically removed from input text before encryption/decryption for all traditional ciphers. DES works with the text as-is.
- **Input Validation**: All inputs are validated. The app will show error messages if invalid text, keys, or formats are provided.
- **Output**: Each algorithm produces correct encryption/decryption results guaranteed to reverse properly.

## DES Notes

- DES encryption returns ciphertext as uppercase hex.
- For DES decryption, provide the ciphertext as hex.
- DES key may be either 8 characters or 16 hex digits.

## Screenshots Description

1. Main Window: shows `Encryption` and `Decryption` buttons and a list of supported algorithms.
2. Algorithm Selection: opens a clean selection screen with all cipher choices.
3. Input Window: shows text input, key field, `Process` and `Copy Result` buttons, and a result output area.

## Requirements

- Python 3.8+
- Tkinter / python3-tk

On Ubuntu/Debian, install the GUI dependency with:

```bash
sudo apt update && sudo apt install python3-tk
```
# Security_Project
