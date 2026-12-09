# Syrox Crypter
Yolo test 1
A simple command-line file encryption and decryption tool written in Python using only the standard library (`os`, `sys`). It encrypts or decrypts single files or all eligible files in the current directory using a repeating-key XOR cipher.
Note: I created this for self-improvement. It may prove insufficient for actual use.
## Features

- **Encrypt a file:** Encrypts a target file into `<filename>.enc` and removes the original file.
- **Decrypt a file:** Restores `<filename>.enc` back to `<filename>` and removes the `.enc` file.
- **Batch directory operations:** Encrypts all non-`.enc` regular files in the current working directory (`.`), or decrypts all `.enc` files in the current working directory.
- **Self-protection & filtering:** Skips its own script/binary names and ignores `.enc` files during encryption.
- **No external dependencies:** Uses only Python built-in modules (`os`, `sys`).

## Usage

Run the script from your terminal:

```bash
python Syrox_Crypter.py
Menu options:

Encrypt a file: Enter a file name with its extension to create <filename>.enc.

Decrypt a file: Enter an .enc file name to restore the original file.

Encrypt everything in path: Encrypts eligible files in the current directory (.).

Decrypt everything in path: Decrypts .enc files in the current directory (.).

Exit: Exits the program.

Notes
Key (KEY): Defined directly inside Syrox_Crypter.py. Change it if desired, and use the same key to decrypt.

File deletion: Both encryption and decryption remove the source file after writing the output file. Test on copies first and keep backups of important files.

Security scope: Repeating-key XOR is intended for basic learning, local experiments, or simple obfuscation—not for securing sensitive data.
