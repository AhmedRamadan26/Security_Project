"""
Rail Fence Cipher Implementation
A transposition cipher that writes text in a zigzag pattern on rails.
"""

from .base import Cipher


class RailFenceCipher(Cipher):
    """
    Rail Fence Cipher: Writes text in a zigzag pattern across a specified
    number of "rails", then reads off each row.

    Example: 3 rails, message "HELLO WORLD"
    H . . . O . . . R . .
    . E . L . W . L . . D
    . . L . . . . . . . .
    """

    @property
    def name(self) -> str:
        return "Rail Fence Cipher"

    @property
    def key_description(self) -> str:
        return "Number of rails (integer 2-10)"

    @property
    def requires_key(self) -> bool:
        return True

    def _build_rails(self, text: str, rails: int) -> list:
        """
        Build the rail matrix for encryption.

        Args:
            text: The text to encrypt
            rails: Number of rails

        Returns:
            List of lists representing each rail
        """
        rail_matrix = [[] for _ in range(rails)]
        direction = -1  # Start going up
        current_rail = 0

        for char in text:
            rail_matrix[current_rail].append(char)
            # Change direction at top or bottom (only for alphabetic)
            if char.isalpha() and (current_rail == 0 or current_rail == rails - 1):
                direction = -direction
            if char.isalpha():
                current_rail += direction

        return rail_matrix

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Rail Fence Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        try:
            rails = int(key)
        except ValueError:
            raise ValueError("Key must be a valid integer")

        if not (2 <= rails <= 10):
            raise ValueError("Number of rails must be between 2 and 10")

        text = text.upper()
        rail_matrix = self._build_rails(text, rails)

        # Read off each rail
        result = []
        for rail in rail_matrix:
            result.extend(rail)

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt using Rail Fence Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        try:
            rails = int(key)
        except ValueError:
            raise ValueError("Key must be a valid integer")

        if not (2 <= rails <= 10):
            raise ValueError("Number of rails must be between 2 and 10")

        if not text:
            return ""

        text = text.upper()

        # Calculate how many characters go on each rail
        rail_lengths = [0] * rails
        direction = -1
        current_rail = 0

        for char in text:
            rail_lengths[current_rail] += 1
            # Change direction at top or bottom (only for alphabetic)
            if char.isalpha() and (current_rail == 0 or current_rail == rails - 1):
                direction = -direction
            if char.isalpha():
                current_rail += direction

        # Distribute characters to rails
        rail_data = []
        start = 0
        for length in rail_lengths:
            rail_data.append(list(text[start:start + length]))
            start += length

        # Reconstruct the message
        result = []
        direction = -1
        current_rail = 0
        rail_indices = [0] * rails

        for char in text:
            if char.isalpha():
                result.append(rail_data[current_rail][rail_indices[current_rail]])
                rail_indices[current_rail] += 1
                if current_rail == 0 or current_rail == rails - 1:
                    direction = -direction
                current_rail += direction
            else:
                result.append(char)

        return ''.join(result)