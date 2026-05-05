"""
Autokey Cipher Implementation
A polyalphabetic cipher where the key is extended with the plaintext.
"""

from .base import Cipher


class AutokeyCipher(Cipher):
    """
    Autokey Cipher: Uses the plaintext itself as part of the key after
    the initial keyword. This makes it harder to break than Vigenere.

    Example: Keyword "KING", Plaintext "HELLO"
    Keystream: K I N G H E L L O (keyword + first letters of plaintext)
    """

    @property
    def name(self) -> str:
        return "Autokey Cipher"

    @property
    def key_description(self) -> str:
        return "Keyword (letters only)"

    @property
    def requires_key(self) -> bool:
        return True

    def _generate_keystream(self, text: str, key: str, is_encryption: bool = True) -> list:
        """
        Generate the keystream for autokey cipher.

        Args:
            text: The text being processed
            key: The initial keyword
            is_encryption: True for encryption, False for decryption

        Returns:
            List of shift values
        """
        key = key.upper()
        keystream = []

        # Add initial keyword letters
        for i, char in enumerate(text):
            if char.isalpha():
                if i < len(key):
                    keystream.append(ord(key[i]) - ord('A'))
                else:
                    # After keyword is exhausted, use plaintext (encryption)
                    # or ciphertext (decryption)
                    if is_encryption:
                        plaintext_idx = i - len(key)
                        if plaintext_idx < len(text) and text[plaintext_idx].isalpha():
                            keystream.append(ord(text[plaintext_idx].upper()) - ord('A'))
                        else:
                            keystream.append(0)
                    else:
                        # For decryption, we need to build keystream differently
                        # This is handled in the decrypt method
                        keystream.append(0)
            else:
                keystream.append(0)

        return keystream

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Autokey Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        result = []
        char_index = 0
        for char in text:
            if char.isalpha():
                if char_index < len(key):
                    shift = ord(key[char_index]) - ord('A')
                else:
                    plaintext_idx = char_index - len(key)
                    if plaintext_idx < len(text) and text[plaintext_idx].isalpha():
                        shift = ord(text[plaintext_idx].upper()) - ord('A')
                    else:
                        shift = 0

                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base + shift) % 26 + base
                result.append(chr(shifted))
                char_index += 1
            else:
                result.append(char)

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt using Autokey Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        result = []
        char_index = 0

        for char in text:
            if char.isalpha():
                # Determine shift value
                if char_index < len(key):
                    shift = ord(key[char_index]) - ord('A')
                else:
                    # Use previously decrypted plaintext
                    plaintext_idx = char_index - len(key)
                    if plaintext_idx >= 0 and plaintext_idx < len(result):
                        shift = ord(result[plaintext_idx].upper()) - ord('A')
                    else:
                        shift = 0

                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base - shift) % 26 + base
                result.append(chr(shifted))
                char_index += 1
            else:
                result.append(char)

        return ''.join(result)