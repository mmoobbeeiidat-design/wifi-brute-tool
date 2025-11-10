"""
Configuration management module.

This module defines default configuration values and settings
for the WiFi brute force tool.
"""

# Default configuration values
DEFAULT_CONFIG = {
    # Connection settings
    'delay': 1.0,  # Delay between attempts in seconds
    'timeout': 10,  # Connection timeout in seconds
    'max_attempts': 0,  # Maximum attempts (0 = unlimited)
    
    # Password generation settings
    'min_password_length': 8,
    'max_password_length': 12,
    'max_generated_passwords': 10000,
    
    # Logging settings
    'log_file': 'wifi_brute.log',
    'verbose': False,
    
    # Output settings
    'output_file': None,
}

# Security settings
SECURITY_CONFIG = {
    'require_confirmation': True,  # Require user confirmation before attack
    'show_warnings': True,  # Show legal warnings
}

# Performance settings
PERFORMANCE_CONFIG = {
    'scan_timeout': 30,  # WiFi scan timeout in seconds
    'profile_cleanup': True,  # Clean up temporary WiFi profiles
}

# Application metadata
APP_METADATA = {
    'name': 'WiFi Brute Force Tool',
    'version': '1.0.0',
    'author': 'WiFi Security Research Team',
    'license': 'MIT',
    'description': 'A professional Wi-Fi password security testing tool',
}

# Legal disclaimer text
LEGAL_DISCLAIMER = """
═══════════════════════════════════════════════════════════════════
                        LEGAL DISCLAIMER
═══════════════════════════════════════════════════════════════════

This software is provided for EDUCATIONAL and RESEARCH purposes ONLY.

By using this tool, you acknowledge and agree that:

1. AUTHORIZATION REQUIRED
   - You will ONLY use this tool on networks you own or have explicit
     written permission to test
   - Unauthorized access to computer networks is ILLEGAL and may be
     prosecuted under federal and state laws

2. NO WARRANTY
   - This software is provided "AS IS" without warranty of any kind
   - The authors are not responsible for any misuse or damage caused

3. LEGAL COMPLIANCE
   - You are solely responsible for complying with all applicable laws
   - Violations may result in civil and criminal penalties

4. ETHICAL USE
   - This tool should only be used for legitimate security testing
   - Respect privacy and security of others at all times

═══════════════════════════════════════════════════════════════════
"""

# Usage guidelines
USAGE_GUIDELINES = """
RESPONSIBLE USE GUIDELINES:

✓ DO:
  - Use only on your own networks
  - Obtain written permission before testing others' networks
  - Use for security research and education
  - Follow responsible disclosure practices
  - Respect all applicable laws and regulations

✗ DON'T:
  - Access networks without authorization
  - Use for malicious purposes
  - Distribute obtained passwords
  - Interfere with normal network operations
  - Ignore legal and ethical boundaries
"""


def get_config(key: str, default=None):
    """
    Get a configuration value.
    
    Args:
        key: Configuration key
        default: Default value if key not found
        
    Returns:
        Configuration value or default
    """
    return DEFAULT_CONFIG.get(key, default)


def validate_config(config: dict) -> bool:
    """
    Validate configuration dictionary.
    
    Args:
        config: Configuration dictionary to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Check required types
    if 'delay' in config and not isinstance(config['delay'], (int, float)):
        return False
    
    if 'timeout' in config and not isinstance(config['timeout'], int):
        return False
    
    if 'max_attempts' in config and not isinstance(config['max_attempts'], int):
        return False
    
    # Check valid ranges
    if config.get('delay', 0) < 0:
        return False
    
    if config.get('timeout', 0) < 1:
        return False
    
    if config.get('max_attempts', 0) < 0:
        return False
    
    return True
