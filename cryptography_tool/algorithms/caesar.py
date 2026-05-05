"""
Caesar Cipher Implementation
A simple substitution cipher where each letter is shifted by a fixed number of positions.
"""

from .base import Cipher


class CaesarCipher(Cipher):
    """
    Caesar Cipher: Shifts each letter in the plaintext by a fixed number
    of positions in the alphabet.

    Example: With shift of 3, A becomes D, B becomes E, etc.
    """

    @property
    def name(self) -> str:
        return "Caesar Cipher"

    @property
    def key_description(self) -> str:
        return "Shift value (integer 1-25)"

    @property
    def requires_key(self) -> bool:
        return True

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Caesar Cipher with the given shift value."""
        self.validate_text(text)
        self.validate_key(key)

        try:
            shift = int(key)
        except ValueError:
            raise ValueError("Key must be a valid integer")

        if not (1 <= shift <= 25):
            raise ValueError("Shift value must be between 1 and 25")

        result = []
        for char in text:
            if char.isalpha():
                # Determine the case and shift accordingly
                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base + shift) % 26 + base
                result.append(chr(shifted))
            else:
                # Non-alphabetic characters remain unchanged
                result.append(char)

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt using Caesar Cipher by shifting backwards."""
        self.validate_text(text)
        self.validate_key(key)

        try:
            shift = int(key)
        except ValueError:
            raise ValueError("Key must be a valid integer")

        if not (1 <= shift <= 25):
            raise ValueError("Shift value must be between 1 and 25")

        # Decryption is just encryption with negative shift
        return self.encrypt(text, str(26 - shift))