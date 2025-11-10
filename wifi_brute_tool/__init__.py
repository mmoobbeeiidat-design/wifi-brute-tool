"""
WiFi Brute Force Tool - A professional Wi-Fi password security testing tool.

This package provides functionality for testing Wi-Fi network security through
controlled brute force password attempts. 

⚠️ WARNING: This tool is for EDUCATIONAL and AUTHORIZED TESTING ONLY.
Unauthorized access to computer networks is illegal.

Modules:
    - cli: Command-line interface
    - scanner: Network scanning functionality
    - brute_forcer: Password brute force engine
    - password_generator: Password list generation
    - logger: Logging utilities
    - config: Configuration management

Author: WiFi Security Research Team
License: MIT (See LICENSE file)
Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "WiFi Security Research Team"
__license__ = "MIT"

# Public API exports
from .brute_forcer import WiFiBruteForcer
from .scanner import WiFiScanner
from .password_generator import PasswordGenerator
from .logger import setup_logger

__all__ = [
    'WiFiBruteForcer',
    'WiFiScanner', 
    'PasswordGenerator',
    'setup_logger',
]
