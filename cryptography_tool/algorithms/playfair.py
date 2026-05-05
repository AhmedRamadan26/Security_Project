"""
Playfair Cipher Implementation
A digraph substitution cipher using a 5x5 matrix of letters.
"""

from .base import Cipher


class PlayfairCipher(Cipher):
    """
    Playfair Cipher: Encrypts pairs of letters (digraphs) using a 5x5
    matrix generated from a keyword.

    Rules:
    1. If both letters are the same, insert X between them
    2. If letters are in the same row, replace with letter to the right
    3. If letters are in the same column, replace with letter below
    4. If letters form a rectangle, replace with letters in same row at corners
    """

    @property
    def name(self) -> str:
        return "Playfair Cipher"

    @property
    def key_description(self) -> str:
        return "Keyword (letters only, at least 1 character)"

    @property
    def requires_key(self) -> bool:
        return True

    def _generate_matrix(self, key: str) -> list:
        """
        Generate the 5x5 Playfair matrix from the key.

        Args:
            key: The keyword

        Returns:
            A 5x5 matrix of letters
        """
        key = key.upper().replace('J', 'I')  # J is treated as I
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

        # Remove duplicates from key while preserving order
        seen = set()
        unique_key = []
        for char in key:
            if char not in seen:
                seen.add(char)
                unique_key.append(char)

        # Build the matrix
        matrix = []
        for char in unique_key:
            if char not in matrix:
                matrix.append(char)

        for char in alphabet:
            if char not in matrix:
                matrix.append(char)

        # Convert to 5x5 matrix
        return [matrix[i*5:(i+1)*5] for i in range(5)]

    def _find_position(self, matrix: list, letter: str) -> tuple:
        """Find the position of a letter in the matrix."""
        letter = letter.upper().replace('J', 'I')
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == letter:
                    return (row, col)
        return None

    def _prepare_text(self, text: str) -> str:
        """
        Prepare text for encryption by handling digrams.

        Args:
            text: The input text

        Returns:
            Prepared text with proper digram formatting
        """
        text = text.upper().replace('J', 'I').replace(' ', '')
        result = []
        i = 0

        while i < len(text):
            result.append(text[i])
            if i + 1 < len(text):
                if text[i] == text[i + 1]:
                    # Same letter - insert X
                    result.append('X')
                else:
                    result.append(text[i + 1])
                    i += 1
            else:
                # Odd length - add X
                result.append('X')
            i += 1

        return ''.join(result)

    def encrypt(self, text: str, key: str) -> str:
        """Encrypt using Playfair Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        matrix = self._generate_matrix(key)
        text = self._prepare_text(text)

        result = []
        for i in range(0, len(text), 2):
            a, b = text[i], text[i + 1]
            pos_a = self._find_position(matrix, a)
            pos_b = self._find_position(matrix, b)

            if pos_a is None or pos_b is None:
                raise ValueError("Invalid letter found in text")

            row_a, col_a = pos_a
            row_b, col_b = pos_b

            if row_a == row_b:
                # Same row - take letter to the right
                result.append(matrix[row_a][(col_a + 1) % 5])
                result.append(matrix[row_b][(col_b + 1) % 5])
            elif col_a == col_b:
                # Same column - take letter below
                result.append(matrix[(row_a + 1) % 5][col_a])
                result.append(matrix[(row_b + 1) % 5][col_b])
            else:
                # Rectangle - take corners
                result.append(matrix[row_a][col_b])
                result.append(matrix[row_b][col_a])

        return ''.join(result)

    def decrypt(self, text: str, key: str) -> str:
        """Decrypt using Playfair Cipher."""
        self.validate_text(text)
        self.validate_key(key)

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        if len(text) % 2 != 0:
            raise ValueError("Ciphertext length must be even")

        matrix = self._generate_matrix(key)

        result = []
        for i in range(0, len(text), 2):
            a, b = text[i], text[i + 1]
            pos_a = self._find_position(matrix, a)
            pos_b = self._find_position(matrix, b)

            if pos_a is None or pos_b is None:
                raise ValueError("Invalid letter found in text")

            row_a, col_a = pos_a
            row_b, col_b = pos_b

            if row_a == row_b:
                # Same row - take letter to the left
                result.append(matrix[row_a][(col_a - 1) % 5])
                result.append(matrix[row_b][(col_b - 1) % 5])
            elif col_a == col_b:
                # Same column - take letter above
                result.append(matrix[(row_a - 1) % 5][col_a])
                result.append(matrix[(row_b - 1) % 5][col_b])
            else:
                # Rectangle - take corners
                result.append(matrix[row_a][col_b])
                result.append(matrix[row_b][col_a])

        # Clean up: remove trailing X and duplicate X markers
        decrypted = ''.join(result)
        # Remove trailing X if it was added for padding
        if len(decrypted) > 1 and decrypted[-1] == 'X':
            decrypted = decrypted[:-1]

        # Remove X that was used to separate duplicate letters
        cleaned = []
        for i, char in enumerate(decrypted):
            if char == 'X' and i > 0 and i < len(decrypted) - 1:
                if cleaned and cleaned[-1] == decrypted[i + 1]:
                    continue
            cleaned.append(char)

        return ''.join(cleaned)