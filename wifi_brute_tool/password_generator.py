"""
Password generation module.

This module provides functionality for generating password lists for
brute force testing, including numeric, alphabetic, alphanumeric, and
common password patterns.
"""

import string
import itertools
from typing import List, Iterator


class PasswordGenerator:
    """
    Password list generator for brute force testing.
    
    Generates various types of password lists including numeric sequences,
    alphabetic combinations, and common password patterns.
    """
    
    def __init__(self):
        """Initialize the password generator."""
        self.charset_numeric = string.digits
        self.charset_alpha = string.ascii_lowercase
        self.charset_alpha_upper = string.ascii_uppercase
        self.charset_alphanumeric = string.ascii_lowercase + string.digits
    
    def generate_numeric(self, min_length: int = 8, max_length: int = 12,
                        max_count: int = 10000) -> List[str]:
        """
        Generate numeric password combinations.
        
        Args:
            min_length: Minimum password length
            max_length: Maximum password length
            max_count: Maximum number of passwords to generate
            
        Returns:
            List[str]: List of generated numeric passwords
            
        Example:
            >>> gen = PasswordGenerator()
            >>> passwords = gen.generate_numeric(4, 6, 100)
        """
        passwords = []
        count = 0
        
        for length in range(min_length, max_length + 1):
            for combo in itertools.product(self.charset_numeric, repeat=length):
                if count >= max_count:
                    return passwords
                passwords.append(''.join(combo))
                count += 1
        
        return passwords
    
    def generate_alpha(self, min_length: int = 8, max_length: int = 12,
                      max_count: int = 10000) -> List[str]:
        """
        Generate alphabetic password combinations (lowercase).
        
        Args:
            min_length: Minimum password length
            max_length: Maximum password length
            max_count: Maximum number of passwords to generate
            
        Returns:
            List[str]: List of generated alphabetic passwords
        """
        passwords = []
        count = 0
        
        for length in range(min_length, max_length + 1):
            for combo in itertools.product(self.charset_alpha, repeat=length):
                if count >= max_count:
                    return passwords
                passwords.append(''.join(combo))
                count += 1
        
        return passwords
    
    def generate_alphanumeric(self, min_length: int = 8, max_length: int = 12,
                             max_count: int = 10000) -> List[str]:
        """
        Generate alphanumeric password combinations.
        
        Args:
            min_length: Minimum password length
            max_length: Maximum password length
            max_count: Maximum number of passwords to generate
            
        Returns:
            List[str]: List of generated alphanumeric passwords
        """
        passwords = []
        count = 0
        
        for length in range(min_length, max_length + 1):
            for combo in itertools.product(self.charset_alphanumeric, repeat=length):
                if count >= max_count:
                    return passwords
                passwords.append(''.join(combo))
                count += 1
        
        return passwords
    
    def generate_common_patterns(self, max_count: int = 10000) -> List[str]:
        """
        Generate common password patterns and variations.
        
        Includes common passwords, keyboard patterns, and sequential patterns.
        
        Args:
            max_count: Maximum number of passwords to generate
            
        Returns:
            List[str]: List of common password patterns
        """
        passwords = []
        
        # Common passwords
        common_base = [
            'password', 'Password', 'PASSWORD', 'Password123',
            '12345678', '123456789', '1234567890',
            'qwerty', 'qwertyui', 'qwertyuiop',
            'asdfghjk', 'asdfghjkl',
            'zxcvbnm',
            'admin', 'Admin', 'administrator',
            'welcome', 'Welcome', 'Welcome123',
            'letmein', 'LetMeIn',
            'monkey', 'dragon', 'master',
            'abc123', 'ABC123',
            '111111', '000000',
            'sunshine', 'princess', 'football',
            'iloveyou', 'ILoveYou',
            'trustno1', 'TrustNo1',
        ]
        
        passwords.extend(common_base)
        
        # Year variations
        current_year = 2024
        years = list(range(current_year - 10, current_year + 1))
        
        for base in ['password', 'admin', 'welcome', 'user']:
            for year in years:
                passwords.append(f"{base}{year}")
                passwords.append(f"{base.capitalize()}{year}")
        
        # Number suffixes
        for base in ['password', 'admin', 'test', 'user', 'guest']:
            for num in range(1, 100):
                passwords.append(f"{base}{num}")
                passwords.append(f"{base}{num:02d}")
        
        # Common patterns with numbers
        for num in range(1, 1000):
            passwords.append(f"{num:08d}")  # 8-digit numbers
            passwords.append(f"pass{num}")
            passwords.append(f"user{num}")
        
        # Keyboard patterns
        keyboard_patterns = [
            'qwerty123', 'asdf1234', 'zxcv1234',
            '1q2w3e4r', '1qaz2wsx', 'qazwsx',
            'q1w2e3r4', 'a1s2d3f4',
        ]
        passwords.extend(keyboard_patterns)
        
        # Date patterns (MMDDYYYY, DDMMYYYY)
        for month in range(1, 13):
            for day in range(1, 32):
                if len(passwords) >= max_count:
                    return passwords[:max_count]
                passwords.append(f"{month:02d}{day:02d}2023")
                passwords.append(f"{day:02d}{month:02d}2023")
        
        # Phone number patterns (10 digits)
        common_area_codes = ['212', '310', '415', '312', '202', '404']
        for area_code in common_area_codes:
            for i in range(100):
                if len(passwords) >= max_count:
                    return passwords[:max_count]
                passwords.append(f"{area_code}{i:07d}")
        
        # Remove duplicates and limit
        passwords = list(dict.fromkeys(passwords))  # Remove duplicates while preserving order
        
        return passwords[:max_count]
    
    def generate_from_wordlist(self, wordlist_path: str) -> List[str]:
        """
        Load passwords from a wordlist file.
        
        Args:
            wordlist_path: Path to wordlist file
            
        Returns:
            List[str]: List of passwords from file
            
        Raises:
            FileNotFoundError: If wordlist file doesn't exist
            IOError: If file cannot be read
        """
        passwords = []
        
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                password = line.strip()
                if password and not password.startswith('#'):  # Skip empty lines and comments
                    passwords.append(password)
        
        return passwords
    
    def generate_hybrid(self, base_words: List[str], 
                       suffixes: List[str] = None,
                       prefixes: List[str] = None,
                       max_count: int = 10000) -> List[str]:
        """
        Generate hybrid passwords by combining base words with prefixes/suffixes.
        
        Args:
            base_words: List of base words
            suffixes: List of suffixes to append (numbers, years, etc.)
            prefixes: List of prefixes to prepend
            max_count: Maximum number of passwords to generate
            
        Returns:
            List[str]: List of hybrid passwords
        """
        if suffixes is None:
            suffixes = [str(i) for i in range(100)] + [str(y) for y in range(2010, 2025)]
        
        if prefixes is None:
            prefixes = ['']
        
        passwords = []
        count = 0
        
        for word in base_words:
            # Base word variations
            variations = [
                word,
                word.capitalize(),
                word.upper(),
                word.lower(),
            ]
            
            for variation in variations:
                # Add base variation
                if count < max_count:
                    passwords.append(variation)
                    count += 1
                
                # Add with suffixes
                for suffix in suffixes:
                    if count >= max_count:
                        return passwords
                    passwords.append(f"{variation}{suffix}")
                    count += 1
                
                # Add with prefixes
                for prefix in prefixes:
                    if count >= max_count:
                        return passwords
                    if prefix:  # Skip empty prefix (already added as base)
                        passwords.append(f"{prefix}{variation}")
                        count += 1
        
        return passwords[:max_count]
