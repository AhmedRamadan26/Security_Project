"""
Vigenere Cipher Implementation
A polyalphabetic substitution cipher using a keyword.
"""

from .base import Cipher


class VigenereCipher(Cipher):
    """
    Vigenere Cipher: Uses a keyword to determine the shift for each letter.
    Each letter is shifted by the corresponding letter in the keyword.

    Example: Keyword "KEY", Plaintext "HELLO"
    H (7) + K (10) = R, E (4) + E (4) = I, L (11) + Y (24) = J, etc.
    """

    @property
    def name(self) -> str:
        return "Vigenere Cipher"

    @property
    def key_description(self) -> str:
        return "Keyword (letters only)"

    @property
    def requires_key(self) -> bool:
        return True

    def _generate_keystream(self, text: str, key: str) -> list:
        """
        Generate the keystream by repeating the key to match text length.

        Args:
            text: The text to encrypt/decrypt
            key: The keyword

        Returns:
            List of shift values
        """
        key = key.upper()
        key_length = len(key)
        text_length = sum(1 for c in text if c.isalpha())

        # Generate keystream matching letter positions
        keystream = []
        key_index = 0

        for char in text:
            if char.isalpha():
                keystream.append(ord(key[key_index % key_length]) - ord('A'))
                key_index += 1
            else:
                keystream.append(0)  # Non-alphabetic chars don't shift

        return keystream

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Vigenere Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        keystream = self._generate_keystream(text, key)
        result = []
        char_index = 0

        for i, char in enumerate(text):
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base + keystream[char_index]) % 26 + base
                result.append(chr(shifted))
                char_index += 1
            else:
                result.append(char)

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt using Vigenere Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        keystream = self._generate_keystream(text, key)
        result = []
        char_index = 0

        for i, char in enumerate(text):
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                # Subtract the keystream value for decryption
                shifted = (ord(char) - base - keystream[char_index]) % 26 + base
                result.append(chr(shifted))
                char_index += 1
            else:
                result.append(char)

        return ''.join(result)