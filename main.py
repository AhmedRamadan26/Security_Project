#!/usr/bin/env python3
"""Entry point for the Cryptography Tool desktop application."""

from cryptography_tool.ui.app import CryptographyToolApp


def main():
    app = CryptographyToolApp()
    app.run()


if __name__ == "__main__":
    main()
