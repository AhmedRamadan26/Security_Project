"""
Monoalphabetic Cipher Implementation
A substitution cipher where each letter is mapped to a fixed replacement letter.
"""

from .base import Cipher


class MonoalphabeticCipher(Cipher):
    """
    Monoalphabetic Cipher: Uses a fixed substitution alphabet.
    The key is a 26-letter string representing the substitution alphabet.

    Example: Key "QWERTYUIOPASDFGHJKLZXCVBNM"
    A -> Q, B -> W, C -> E, etc.
    """

    @property
    def name(self) -> str:
        return "Monoalphabetic Cipher"

    @property
    def key_description(self) -> str:
        return "26-letter substitution key (all unique letters)"

    @property
    def requires_key(self) -> bool:
        return True

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Monoalphabetic substitution."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if len(key) != 26:
            raise ValueError("Key must be exactly 26 letters")

        if len(set(key)) != 26:
            raise ValueError("Key must contain all unique letters")

        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        # Create the substitution mapping
        substitution = {chr(i): key[i - ord('A')] for i in range(ord('A'), ord('Z') + 1)}

        result = []
        for char in text:
            if char.upper() in substitution:
                # Preserve the case
                is_upper = char.isupper()
                mapped = substitution[char.upper()]
                result.append(mapped if is_upper else mapped.lower())
            else:
                result.append(char)

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt by reversing the substitution."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if len(key) != 26:
            raise ValueError("Key must be exactly 26 letters")

        if len(set(key)) != 26:
            raise ValueError("Key must contain all unique letters")

        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        # Create the reverse mapping (ciphertext -> plaintext)
        reverse_substitution = {key[i - ord('A')]: chr(i) for i in range(ord('A'), ord('Z') + 1)}

        result = []
        for char in text:
            if char.upper() in reverse_substitution:
                is_upper = char.isupper()
                mapped = reverse_substitution[char.upper()]
                result.append(mapped if is_upper else mapped.lower())
            else:
                result.append(char)

        return ''.join(result)