"""
DES Cipher Implementation
A full DES implementation using only Python built-ins and no external crypto libraries.
"""

from .base import Cipher

# DES tables and constants
IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
]

FP = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25,
]

E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1,
]

P = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25,
]

PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
]

PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
]

ROTATIONS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

S_BOXES = [
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
    ],
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9],
    ],
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12],
    ],
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14],
    ],
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3],
    ],
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13],
    ],
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12],
    ],
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11],
    ],
]


class DESCipher(Cipher):
    @property
    def name(self) -> str:
        return "DES"

    @property
    def key_description(self) -> str:
        return "8-character key or 16-digit hex key"

    @property
    def requires_key(self) -> bool:
        return True

    def _permute(self, bits: list, table: list) -> list:
        return [bits[pos - 1] for pos in table]

    def _left_rotate(self, bits: list, count: int) -> list:
        return bits[count:] + bits[:count]

    def _bytes_to_bits(self, data: bytes) -> list:
        bits = []
        for byte in data:
            bits.extend([(byte >> shift) & 1 for shift in reversed(range(8))])
        return bits

    def _bits_to_bytes(self, bits: list) -> bytes:
        output = bytearray()
        for i in range(0, len(bits), 8):
            byte = 0
            for bit in bits[i:i + 8]:
                byte = (byte << 1) | bit
            output.append(byte)
        return bytes(output)

    def _validate_key_string(self, key: str) -> bytes:
        cleaned = key.strip()
        if len(cleaned) == 8:
            key_bytes = cleaned.encode('utf-8')
        elif len(cleaned) == 16:
            try:
                key_bytes = bytes.fromhex(cleaned)
            except ValueError:
                raise ValueError("Hex key must contain only hex digits")
        else:
            raise ValueError("Key must be 8 characters or 16 hex digits")

        if len(key_bytes) != 8:
            raise ValueError("Key must represent exactly 8 bytes")

        return key_bytes

    def _prepare_key(self, key_bytes: bytes) -> list:
        key_bits = self._bytes_to_bits(key_bytes)
        key56 = self._permute(key_bits, PC1)
        left = key56[:28]
        right = key56[28:]
        round_keys = []

        for rotation in ROTATIONS:
            left = self._left_rotate(left, rotation)
            right = self._left_rotate(right, rotation)
            round_keys.append(self._permute(left + right, PC2))

        return round_keys

    def _sbox_substitute(self, bits: list) -> list:
        output_bits = []
        for box_index in range(8):
            block = bits[box_index * 6:(box_index + 1) * 6]
            row = (block[0] << 1) | block[5]
            column = (block[1] << 3) | (block[2] << 2) | (block[3] << 1) | block[4]
            value = S_BOXES[box_index][row][column]
            output_bits.extend([(value >> shift) & 1 for shift in reversed(range(4))])
        return output_bits

    def _feistel(self, right: list, round_key: list) -> list:
        expanded = self._permute(right, E)
        xored = [bit ^ key_bit for bit, key_bit in zip(expanded, round_key)]
        substituted = self._sbox_substitute(xored)
        return self._permute(substituted, P)

    def _process_block(self, block_bits: list, round_keys: list, decrypt: bool = False) -> list:
        permuted = self._permute(block_bits, IP)
        left, right = permuted[:32], permuted[32:]

        keys = reversed(round_keys) if decrypt else round_keys
        for round_key in keys:
            next_left = right
            right = [l ^ f for l, f in zip(left, self._feistel(right, round_key))]
            left = next_left

        return self._permute(right + left, FP)

    def _pad_data(self, data: bytes) -> bytes:
        pad_length = 8 - (len(data) % 8)
        if pad_length == 0:
            pad_length = 8
        return data + bytes([pad_length]) * pad_length

    def _unpad_data(self, data: bytes) -> bytes:
        if not data:
            return data
        pad_length = data[-1]
        if pad_length < 1 or pad_length > 8:
            raise ValueError("Invalid padding detected")
        if data[-pad_length:] != bytes([pad_length]) * pad_length:
            raise ValueError("Invalid padding detected")
        return data[:-pad_length]

    def encrypt(self, text: str, key: str) -> str:
        self.validate_text(text)
        self.validate_key(key)

        key_bytes = self._validate_key_string(key)
        data = text.encode('utf-8')
        padded_data = self._pad_data(data)
        round_keys = self._prepare_key(key_bytes)

        ciphertext = bytearray()
        for block_start in range(0, len(padded_data), 8):
            block = padded_data[block_start:block_start + 8]
            block_bits = self._bytes_to_bits(block)
            encrypted_bits = self._process_block(block_bits, round_keys, decrypt=False)
            ciphertext.extend(self._bits_to_bytes(encrypted_bits))

        return ciphertext.hex().upper()

    def decrypt(self, text: str, key: str) -> str:
        self.validate_text(text)
        self.validate_key(key)

        key_bytes = self._validate_key_string(key)
        ciphertext = bytes.fromhex(text.strip())
        if len(ciphertext) % 8 != 0:
            raise ValueError("Ciphertext must be a multiple of 16 hex characters")

        round_keys = self._prepare_key(key_bytes)
        plaintext = bytearray()
        for block_start in range(0, len(ciphertext), 8):
            block = ciphertext[block_start:block_start + 8]
            block_bits = self._bytes_to_bits(block)
            decrypted_bits = self._process_block(block_bits, round_keys, decrypt=True)
            plaintext.extend(self._bits_to_bytes(decrypted_bits))

        unpadded = self._unpad_data(bytes(plaintext))
        return unpadded.decode('utf-8', errors='replace')
