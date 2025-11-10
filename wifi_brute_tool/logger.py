"""
Logging configuration module.

This module provides logging utilities for the WiFi brute force tool,
including both file and console logging with configurable verbosity.
"""

import logging
import sys
from typing import Optional


def setup_logger(name: str = 'wifi_brute_tool', 
                log_file: Optional[str] = 'wifi_brute.log',
                verbose: bool = False) -> logging.Logger:
    """
    Configure and return a logger instance.
    
    Sets up logging to both file and console with appropriate formatting
    and log levels based on verbosity setting.
    
    Args:
        name: Logger name (default: 'wifi_brute_tool')
        log_file: Path to log file, None to disable file logging (default: 'wifi_brute.log')
        verbose: Enable verbose (DEBUG level) logging (default: False)
        
    Returns:
        logging.Logger: Configured logger instance
        
    Example:
        >>> logger = setup_logger('my_app', 'app.log', verbose=True)
        >>> logger.info('Application started')
        >>> logger.debug('Debug information')
    """
    # Create logger
    logger = logging.getLogger(name)
    
    # Set level based on verbosity
    if verbose:
        logger.setLevel(logging.DEBUG)
        console_level = logging.DEBUG
    else:
        logger.setLevel(logging.INFO)
        console_level = logging.INFO
    
    # Remove existing handlers to avoid duplicates
    logger.handlers.clear()
    
    # Create formatters
    file_formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    console_formatter = logging.Formatter(
        fmt='[%(levelname)s] %(message)s'
    )
    
    # File handler
    if log_file:
        try:
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setLevel(logging.DEBUG)  # Always log everything to file
            file_handler.setFormatter(file_formatter)
            logger.addHandler(file_handler)
        except Exception as e:
            print(f"Warning: Could not create log file: {e}", file=sys.stderr)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(console_level)
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)
    
    # Prevent propagation to root logger
    logger.propagate = False
    
    return logger


def get_logger(name: str = 'wifi_brute_tool') -> logging.Logger:
    """
    Get an existing logger instance by name.
    
    Args:
        name: Logger name (default: 'wifi_brute_tool')
        
    Returns:
        logging.Logger: Logger instance
    """
    return logging.getLogger(name)
