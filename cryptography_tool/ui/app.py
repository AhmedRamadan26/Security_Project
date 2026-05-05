"""
Tkinter-based GUI for the Cryptography Tool.
This file keeps UI logic separated from cipher algorithm implementations.
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

from cryptography_tool.algorithms import ALGORITHMS


class CryptographyToolApp:
    """Main application class that manages the desktop GUI."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cryptography Tool")
        self.root.geometry("760x540")
        self.root.configure(bg="#1f1b24")
        self.root.resizable(False, False)

        self.action = None
        self.algorithm_name = None
        self.algorithm = None

        self._configure_style()
        self._build_main_window()

    def _configure_style(self):
        self.style = ttk.Style(self.root)
        self.style.theme_use("clam")
        self.style.configure("TButton", font=("Segoe UI", 11), padding=10)
        self.style.configure("TLabel", font=("Segoe UI", 11), background="#1f1b24", foreground="#ffffff")
        self.style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), foreground="#ffffff")
        self.style.configure("SubHeader.TLabel", font=("Segoe UI", 12), foreground="#d4d4dc")
        self.style.configure("Card.TFrame", background="#2a2734")
        self.style.configure("Card.TLabel", background="#2a2734", foreground="#ffffff")
        self.style.configure("Accent.TButton", font=("Segoe UI", 11, "bold"), foreground="#ffffff", background="#5d5ff6")
        self.style.map(
            "Accent.TButton",
            background=[("active", "#4b4fcc")],
        )

    def _build_main_window(self):
        container = ttk.Frame(self.root, style="Card.TFrame", padding=20)
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        title = ttk.Label(container, text="Cryptography Tool", style="Header.TLabel")
        title.pack(pady=(0, 10))

        subtitle = ttk.Label(container, text="Choose an action to encrypt or decrypt text using classic ciphers.", style="SubHeader.TLabel", wraplength=700)
        subtitle.pack(pady=(0, 20))

        buttons_frame = ttk.Frame(container, style="Card.TFrame")
        buttons_frame.pack(fill=tk.X, pady=10)

        encrypt_button = ttk.Button(buttons_frame, text="Encryption", style="Accent.TButton", command=lambda: self._open_algorithm_selection("Encryption"))
        decrypt_button = ttk.Button(buttons_frame, text="Decryption", style="Accent.TButton", command=lambda: self._open_algorithm_selection("Decryption"))

        encrypt_button.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=10, pady=5)
        decrypt_button.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=10, pady=5)

        info_frame = ttk.Frame(container, style="Card.TFrame")
        info_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))

        supported = ttk.Label(info_frame, text="Supported Algorithms:", style="Card.TLabel")
        supported.pack(anchor=tk.W)
        algorithm_list = ttk.Label(info_frame, text="• Caesar Cipher\n• Monoalphabetic Cipher\n• Playfair Cipher\n• Vigenere Cipher\n• Autokey Cipher\n• Rail Fence Cipher\n• Row Transposition Cipher\n• DES", style="Card.TLabel", justify=tk.LEFT)
        algorithm_list.pack(anchor=tk.W, pady=(5, 0))

        notes = ttk.Label(info_frame, text="Tip: Use DES in hex mode. Encryption returns ciphertext as HEX.", style="SubHeader.TLabel", wraplength=700)
        notes.pack(anchor=tk.W, pady=(15, 0))

    def _open_algorithm_selection(self, action: str):
        self.action = action
        selection_window = tk.Toplevel(self.root)
        selection_window.title(f"{action} - Select Algorithm")
        selection_window.configure(bg="#181520")
        selection_window.geometry("520x520")
        selection_window.resizable(False, False)

        frame = ttk.Frame(selection_window, style="Card.TFrame", padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        title = ttk.Label(frame, text=f"{action} Mode", style="Header.TLabel")
        title.pack(pady=(0, 10))

        instructions = ttk.Label(frame, text="Select one cipher algorithm to continue.", style="SubHeader.TLabel")
        instructions.pack(pady=(0, 20))

        list_container = ttk.Frame(frame, style="Card.TFrame")
        list_container.pack(fill=tk.BOTH, expand=True)

        canvas = tk.Canvas(list_container, bg="#2a2734", highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_container, orient=tk.VERTICAL, command=canvas.yview)
        list_frame = ttk.Frame(canvas, style="Card.TFrame")

        list_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=list_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        for algorithm_name in ALGORITHMS.keys():
            button = ttk.Button(
                list_frame,
                text=algorithm_name,
                command=lambda name=algorithm_name: self._open_input_window(selection_window, name),
                style="Accent.TButton",
            )
            button.pack(fill=tk.X, pady=6)

        back_button = ttk.Button(frame, text="Back to Main", command=selection_window.destroy)
        back_button.pack(side=tk.BOTTOM, pady=10)

    def _open_input_window(self, parent_window: tk.Toplevel, algorithm_name: str):
        parent_window.destroy()
        self.algorithm_name = algorithm_name
        self.algorithm = ALGORITHMS[algorithm_name]()

        input_window = tk.Toplevel(self.root)
        input_window.title(f"{self.action} - {algorithm_name}")
        input_window.configure(bg="#181520")
        input_window.geometry("780x640")
        input_window.resizable(False, False)

        frame = ttk.Frame(input_window, style="Card.TFrame", padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        title = ttk.Label(frame, text=f"{algorithm_name}", style="Header.TLabel")
        title.pack(pady=(0, 8))

        direction_text = "Plain text to encrypt" if self.action == "Encryption" else "Cipher text to decrypt"
        direction = ttk.Label(frame, text=direction_text, style="SubHeader.TLabel")
        direction.pack(pady=(0, 12))

        input_label = ttk.Label(frame, text="Input Text:", style="Card.TLabel")
        input_label.pack(anchor=tk.W)
        self.input_text = scrolledtext.ScrolledText(frame, wrap=tk.WORD, width=80, height=10, font=("Segoe UI", 10))
        self.input_text.pack(fill=tk.BOTH, pady=(4, 14))

        key_label = ttk.Label(frame, text=f"Key: {self.algorithm.key_description}", style="Card.TLabel")
        key_label.pack(anchor=tk.W)
        self.key_entry = ttk.Entry(frame, font=("Segoe UI", 11))
        self.key_entry.pack(fill=tk.X, pady=(4, 14))

        button_frame = ttk.Frame(frame, style="Card.TFrame")
        button_frame.pack(fill=tk.X, pady=(0, 12))

        process_button = ttk.Button(button_frame, text="Process", command=self._process_text, style="Accent.TButton")
        process_button.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 8))

        copy_button = ttk.Button(button_frame, text="Copy Result", command=self._copy_output)
        copy_button.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(8, 0))

        output_label = ttk.Label(frame, text="Result:", style="Card.TLabel")
        output_label.pack(anchor=tk.W)
        self.output_text = scrolledtext.ScrolledText(frame, wrap=tk.WORD, width=80, height=10, font=("Segoe UI", 10))
        self.output_text.configure(state=tk.DISABLED)
        self.output_text.pack(fill=tk.BOTH, pady=(4, 14))

        help_text = "Spaces are automatically removed during processing. DES uses 8-character keys or 16-digit hex. Encryption returns DES as HEX."
        self.help_label = ttk.Label(frame, text=help_text, style="SubHeader.TLabel", wraplength=720)
        self.help_label.pack(pady=(0, 6))

        back_button = ttk.Button(frame, text="Back to Algorithms", command=input_window.destroy)
        back_button.pack(side=tk.BOTTOM, pady=8)

    def _process_text(self):
        text_value = self.input_text.get("1.0", tk.END).strip()
        key_value = self.key_entry.get().strip()

        try:
            if not text_value:
                raise ValueError("Input text cannot be empty.")
            if self.algorithm.requires_key and not key_value:
                raise ValueError("Key is required for this algorithm.")

            # Remove spaces for traditional ciphers (except DES which handles bytes)
            if self.algorithm_name != "DES":
                processed_text = text_value.replace(" ", "")
            else:
                processed_text = text_value

            if self.action == "Encryption":
                result = self.algorithm.encrypt(processed_text, key_value)
            else:
                result = self.algorithm.decrypt(processed_text, key_value)

            self.output_text.configure(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, result)
            self.output_text.configure(state=tk.DISABLED)
        except ValueError as error:
            messagebox.showerror("Validation Error", str(error))
        except Exception as error:
            messagebox.showerror("Processing Error", f"An unexpected error occurred: {error}")


    def _copy_output(self):
        result = self.output_text.get("1.0", tk.END).strip()
        if not result:
            messagebox.showinfo("Copy Result", "No result available to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        messagebox.showinfo("Copy Result", "Result copied to clipboard.")

    def run(self):
        self.root.mainloop()
