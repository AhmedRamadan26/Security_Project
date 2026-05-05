"""
Cryptography Tool - Algorithms Package
All cipher algorithms are exported here for easy importing.
"""

from .base import Cipher
from .caesar import CaesarCipher
from .monoalphabetic import MonoalphabeticCipher
from .playfair import PlayfairCipher
from .vigenere import VigenereCipher
from .autokey import AutokeyCipher
from .rail_fence import RailFenceCipher
from .row_transposition import RowTranspositionCipher
from .des import DESCipher

__all__ = [
    'Cipher',
    'CaesarCipher',
    'MonoalphabeticCipher',
    'PlayfairCipher',
    'VigenereCipher',
    'AutokeyCipher',
    'RailFenceCipher',
    'RowTranspositionCipher',
    'DESCipher',
]

# Algorithm display names mapping
ALGORITHMS = {
    'Caesar Cipher': CaesarCipher,
    'Monoalphabetic Cipher': MonoalphabeticCipher,
    'Playfair Cipher': PlayfairCipher,
    'Vigenere Cipher': VigenereCipher,
    'Autokey Cipher': AutokeyCipher,
    'Rail Fence Cipher': RailFenceCipher,
    'Row Transposition Cipher': RowTranspositionCipher,
    'DES': DESCipher,
}