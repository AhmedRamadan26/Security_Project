"""
Row Transposition Cipher Implementation
A transposition cipher that writes text in rows and reads in columns based on key order.
"""

from .base import Cipher


class RowTranspositionCipher(Cipher):
    """
    Row Transposition Cipher: Writes text in rows of key length,
    then reads columns in the order specified by the key.

    Example: Key "3142" (means read column 3 first, then 1, then 4, then 2)
    Text "HELLOWORLD" written in 4 columns:
    H E L L
    O W O R
    L D X X (padding with X)

    Read columns in order 3,1,4,2: LHO LDEOW RXL
    """

    @property
    def name(self) -> str:
        return "Row Transposition Cipher"

    @property
    def key_description(self) -> str:
        return "Key as number sequence (e.g., 3142 for 4 columns)"

    @property
    def requires_key(self) -> bool:
        return True

    def _validate_key(self, key: str) -> tuple:
        """
        Validate and parse the key.

        Args:
            key: The key string

        Returns:
            Tuple of (num_columns, column_order)
        """
        key_clean = key.replace(' ', '')
        num_columns = len(key_clean)

        if num_columns < 2:
            raise ValueError("Key must contain at least 2 digits")

        # Check if all digits are unique and form a valid permutation
        digits = []
        for char in key_clean:
            if not char.isdigit():
                raise ValueError("Key must contain only digits")
            d = int(char)
            if d < 1 or d > num_columns:
                raise ValueError(f"Digits must be between 1 and {num_columns}")
            if d in digits:
                raise ValueError("All digits must be unique")
            digits.append(d)

        # Convert to 0-based index
        column_order = [d - 1 for d in digits]

        return num_columns, column_order

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Row Transposition Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        num_columns, column_order = self._validate_key(key)
        text = text.upper().replace(' ', '')

        # Calculate number of rows needed
        num_rows = (len(text) + num_columns - 1) // num_columns

        # Pad text if necessary
        padded_text = text.ljust(num_rows * num_columns, 'X')

        # Create row matrix
        rows = []
        for i in range(num_rows):
            row = list(padded_text[i * num_columns:(i + 1) * num_columns])
            rows.append(row)

        # Read columns in key order
        result = []
        for col_idx in column_order:
            for row in rows:
                result.append(row[col_idx])

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt using Row Transposition Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        num_columns, column_order = self._validate_key(key)

        if not text:
            return ""

        text = text.upper().replace(' ', '')
        num_rows = len(text) // num_columns

        if len(text) % num_columns != 0:
            raise ValueError("Invalid ciphertext length")

        # Create empty matrix
        matrix = [['' for _ in range(num_columns)] for _ in range(num_rows)]

        # Fill matrix column by column in key order
        text_index = 0
        for col_idx in column_order:
            for row in range(num_rows):
                matrix[row][col_idx] = text[text_index]
                text_index += 1

        # Read row by row
        result = []
        for row in matrix:
            result.extend(row)

        return ''.join(result).rstrip('X')