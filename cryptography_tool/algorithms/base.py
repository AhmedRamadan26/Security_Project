"""
Base Cipher Interface
All cipher algorithms inherit from this abstract base class.
"""

from abc import ABC, abstractmethod


class Cipher(ABC):
    """
    Abstract base class for all cipher algorithms.
    Defines the interface that all ciphers must implement.
    """

    @abstractmethod
    def encrypt(self, text: str, key: str) -> str:
        """
        Encrypt the given text using the provided key.

        Args:
            text: The plaintext to encrypt
            key: The encryption key

        Returns:
            The encrypted ciphertext

        Raises:
            ValueError: If inputs are invalid
        """
        pass

    @abstractmethod
    def decrypt(self, text: str, key: str) -> str:
        """
        Decrypt the given ciphertext using the provided key.

        Args:
            text: The ciphertext to decrypt
            key: The decryption key

        Returns:
            The decrypted plaintext

        Raises:
            ValueError: If inputs are invalid
        """
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the display name of the cipher."""
        pass

    @property
    @abstractmethod
    def key_description(self) -> str:
        """Return a description of what the key represents."""
        pass

    @property
    @abstractmethod
    def requires_key(self) -> bool:
        """Return whether this cipher requires a key."""
        pass

    def validate_text(self, text: str) -> None:
        """
        Validate that the text input is not empty.

        Args:
            text: The text to validate

        Raises:
            ValueError: If text is empty or None
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

    def validate_key(self, key: str) -> None:
        """
        Validate that the key input is not empty.

        Args:
            key: The key to validate

        Raises:
            ValueError: If key is empty or None
        """
        if not key or not key.strip():
            raise ValueError("Key cannot be empty")