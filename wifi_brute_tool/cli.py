"""
Command-line interface for WiFi Brute Force Tool.

This module provides the CLI functionality for interacting with the WiFi
brute force testing tool, including argument parsing and user interface.
"""

import argparse
import sys
import os
from typing import Optional

from .scanner import WiFiScanner
from .brute_forcer import WiFiBruteForcer
from .password_generator import PasswordGenerator
from .logger import setup_logger
from .config import DEFAULT_CONFIG


def print_banner():
    """Display the application banner with legal warning."""
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║           WiFi Brute Force Tool v1.0.0                        ║
║           Educational & Authorized Testing Only               ║
╚═══════════════════════════════════════════════════════════════╝

⚠️  LEGAL WARNING ⚠️
This tool is designed for EDUCATIONAL PURPOSES and AUTHORIZED 
SECURITY TESTING ONLY. Unauthorized access to computer networks 
is ILLEGAL and punishable by law.

By using this tool, you agree that:
✓ You have explicit authorization to test the target network
✓ You understand the legal implications of unauthorized access
✓ You accept full responsibility for your actions
    """
    print(banner)


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.
    
    Returns:
        argparse.ArgumentParser: Configured argument parser
    """
    parser = argparse.ArgumentParser(
        prog='wifi-brute-tool',
        description='WiFi Password Security Testing Tool',
        epilog='Use responsibly and only on networks you own or have permission to test.',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    # Main action group
    action_group = parser.add_mutually_exclusive_group(required=True)
    action_group.add_argument(
        '-s', '--scan',
        action='store_true',
        help='Scan for available WiFi networks'
    )
    action_group.add_argument(
        '-a', '--attack',
        action='store_true',
        help='Perform brute force attack on specified network'
    )
    
    # Network specification
    parser.add_argument(
        '-t', '--target',
        type=str,
        metavar='SSID',
        help='Target network SSID (required for attack mode)'
    )
    
    # Password source options
    password_group = parser.add_mutually_exclusive_group()
    password_group.add_argument(
        '-w', '--wordlist',
        type=str,
        metavar='FILE',
        help='Path to password wordlist file'
    )
    password_group.add_argument(
        '-g', '--generate',
        type=str,
        metavar='PATTERN',
        choices=['numeric', 'alpha', 'alphanumeric', 'common'],
        help='Generate passwords (numeric/alpha/alphanumeric/common)'
    )
    
    # Password generation options
    parser.add_argument(
        '--min-length',
        type=int,
        default=8,
        metavar='N',
        help='Minimum password length for generation (default: 8)'
    )
    parser.add_argument(
        '--max-length',
        type=int,
        default=12,
        metavar='N',
        help='Maximum password length for generation (default: 12)'
    )
    parser.add_argument(
        '--max-passwords',
        type=int,
        default=10000,
        metavar='N',
        help='Maximum number of passwords to generate (default: 10000)'
    )
    
    # Attack options
    parser.add_argument(
        '-d', '--delay',
        type=float,
        default=1.0,
        metavar='SECONDS',
        help='Delay between attempts in seconds (default: 1.0)'
    )
    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        metavar='SECONDS',
        help='Connection timeout in seconds (default: 10)'
    )
    parser.add_argument(
        '--max-attempts',
        type=int,
        default=0,
        metavar='N',
        help='Maximum number of attempts (0 = unlimited, default: 0)'
    )
    
    # Output options
    parser.add_argument(
        '-o', '--output',
        type=str,
        metavar='FILE',
        help='Save results to file'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    parser.add_argument(
        '--log-file',
        type=str,
        metavar='FILE',
        help='Log file path (default: wifi_brute.log)'
    )
    
    # Version
    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )
    
    return parser


def validate_args(args: argparse.Namespace) -> bool:
    """
    Validate command-line arguments.
    
    Args:
        args: Parsed command-line arguments
        
    Returns:
        bool: True if arguments are valid, False otherwise
    """
    # Attack mode requires target
    if args.attack and not args.target:
        print("❌ Error: Attack mode requires --target SSID", file=sys.stderr)
        return False
    
    # Attack mode requires password source
    if args.attack and not args.wordlist and not args.generate:
        print("❌ Error: Attack mode requires --wordlist or --generate", file=sys.stderr)
        return False
    
    # Validate wordlist file exists
    if args.wordlist and not os.path.isfile(args.wordlist):
        print(f"❌ Error: Wordlist file not found: {args.wordlist}", file=sys.stderr)
        return False
    
    # Validate password length
    if args.min_length < 1 or args.max_length < 1:
        print("❌ Error: Password length must be positive", file=sys.stderr)
        return False
    
    if args.min_length > args.max_length:
        print("❌ Error: Min length cannot be greater than max length", file=sys.stderr)
        return False
    
    # Validate delay
    if args.delay < 0:
        print("❌ Error: Delay cannot be negative", file=sys.stderr)
        return False
    
    return True


def run_scan_mode(args: argparse.Namespace, logger) -> int:
    """
    Execute network scanning mode.
    
    Args:
        args: Parsed command-line arguments
        logger: Logger instance
        
    Returns:
        int: Exit code (0 for success, 1 for failure)
    """
    print("\n🔍 Scanning for WiFi networks...\n")
    logger.info("Starting WiFi network scan")
    
    scanner = WiFiScanner()
    networks = scanner.scan()
    
    if not networks:
        print("❌ No WiFi networks found")
        logger.warning("No networks detected in scan")
        return 1
    
    print(f"✅ Found {len(networks)} network(s):\n")
    print(f"{'SSID':<30} {'Signal':<10} {'Security':<15}")
    print("-" * 55)
    
    for network in networks:
        ssid = network.get('ssid', 'Hidden')
        signal = network.get('signal', 'N/A')
        security = network.get('security', 'Unknown')
        print(f"{ssid:<30} {signal:<10} {security:<15}")
    
    logger.info(f"Scan complete: {len(networks)} networks found")
    
    # Save to file if requested
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write("WiFi Network Scan Results\n")
                f.write("=" * 55 + "\n\n")
                f.write(f"{'SSID':<30} {'Signal':<10} {'Security':<15}\n")
                f.write("-" * 55 + "\n")
                for network in networks:
                    ssid = network.get('ssid', 'Hidden')
                    signal = network.get('signal', 'N/A')
                    security = network.get('security', 'Unknown')
                    f.write(f"{ssid:<30} {signal:<10} {security:<15}\n")
            print(f"\n💾 Results saved to: {args.output}")
            logger.info(f"Scan results saved to {args.output}")
        except Exception as e:
            print(f"\n❌ Error saving results: {e}", file=sys.stderr)
            logger.error(f"Failed to save scan results: {e}")
    
    return 0


def run_attack_mode(args: argparse.Namespace, logger) -> int:
    """
    Execute brute force attack mode.
    
    Args:
        args: Parsed command-line arguments
        logger: Logger instance
        
    Returns:
        int: Exit code (0 for success, 1 for failure, 2 for no password found)
    """
    print(f"\n🎯 Target Network: {args.target}")
    logger.info(f"Starting attack on target: {args.target}")
    
    # Get password list
    passwords = []
    
    if args.wordlist:
        print(f"📖 Loading wordlist: {args.wordlist}")
        logger.info(f"Loading wordlist from {args.wordlist}")
        try:
            with open(args.wordlist, 'r', encoding='utf-8', errors='ignore') as f:
                passwords = [line.strip() for line in f if line.strip()]
            print(f"✅ Loaded {len(passwords)} passwords")
            logger.info(f"Loaded {len(passwords)} passwords from wordlist")
        except Exception as e:
            print(f"❌ Error loading wordlist: {e}", file=sys.stderr)
            logger.error(f"Failed to load wordlist: {e}")
            return 1
    
    elif args.generate:
        print(f"🔧 Generating {args.generate} passwords...")
        logger.info(f"Generating passwords: type={args.generate}, "
                   f"min={args.min_length}, max={args.max_length}")
        
        generator = PasswordGenerator()
        
        if args.generate == 'numeric':
            passwords = generator.generate_numeric(
                args.min_length, args.max_length, args.max_passwords
            )
        elif args.generate == 'alpha':
            passwords = generator.generate_alpha(
                args.min_length, args.max_length, args.max_passwords
            )
        elif args.generate == 'alphanumeric':
            passwords = generator.generate_alphanumeric(
                args.min_length, args.max_length, args.max_passwords
            )
        elif args.generate == 'common':
            passwords = generator.generate_common_patterns(args.max_passwords)
        
        print(f"✅ Generated {len(passwords)} passwords")
        logger.info(f"Generated {len(passwords)} passwords")
    
    if not passwords:
        print("❌ No passwords to test", file=sys.stderr)
        logger.error("No passwords available for testing")
        return 1
    
    # Limit attempts if specified
    if args.max_attempts > 0 and len(passwords) > args.max_attempts:
        passwords = passwords[:args.max_attempts]
        print(f"⚠️  Limited to {args.max_attempts} attempts")
        logger.info(f"Limited password list to {args.max_attempts} attempts")
    
    # Create brute forcer
    brute_forcer = WiFiBruteForcer(
        ssid=args.target,
        delay=args.delay,
        timeout=args.timeout,
        verbose=args.verbose
    )
    
    # Start attack
    print(f"\n🚀 Starting brute force attack...")
    print(f"⏱️  Delay: {args.delay}s | Timeout: {args.timeout}s")
    print(f"📊 Total passwords to test: {len(passwords)}\n")
    logger.info(f"Attack started: {len(passwords)} passwords, "
               f"delay={args.delay}s, timeout={args.timeout}s")
    
    result = brute_forcer.start(passwords)
    
    # Display results
    print("\n" + "=" * 60)
    if result['success']:
        print(f"✅ SUCCESS! Password found: {result['password']}")
        print(f"⏱️  Time elapsed: {result['time_elapsed']:.2f} seconds")
        print(f"🔢 Attempts made: {result['attempts']}")
        logger.info(f"Attack successful: password found in {result['attempts']} attempts")
        
        # Save result if requested
        if args.output:
            try:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(f"WiFi Brute Force Attack Results\n")
                    f.write(f"{'=' * 60}\n\n")
                    f.write(f"Target SSID: {args.target}\n")
                    f.write(f"Status: SUCCESS\n")
                    f.write(f"Password: {result['password']}\n")
                    f.write(f"Attempts: {result['attempts']}\n")
                    f.write(f"Time Elapsed: {result['time_elapsed']:.2f} seconds\n")
                print(f"\n💾 Results saved to: {args.output}")
                logger.info(f"Attack results saved to {args.output}")
            except Exception as e:
                print(f"\n❌ Error saving results: {e}", file=sys.stderr)
                logger.error(f"Failed to save results: {e}")
        
        return 0
    else:
        print(f"❌ FAILED: Password not found")
        print(f"⏱️  Time elapsed: {result['time_elapsed']:.2f} seconds")
        print(f"🔢 Attempts made: {result['attempts']}")
        logger.info(f"Attack failed: password not found after {result['attempts']} attempts")
        
        # Save result if requested
        if args.output:
            try:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(f"WiFi Brute Force Attack Results\n")
                    f.write(f"{'=' * 60}\n\n")
                    f.write(f"Target SSID: {args.target}\n")
                    f.write(f"Status: FAILED\n")
                    f.write(f"Attempts: {result['attempts']}\n")
                    f.write(f"Time Elapsed: {result['time_elapsed']:.2f} seconds\n")
                print(f"\n💾 Results saved to: {args.output}")
                logger.info(f"Attack results saved to {args.output}")
            except Exception as e:
                print(f"\n❌ Error saving results: {e}", file=sys.stderr)
                logger.error(f"Failed to save results: {e}")
        
        return 2
    print("=" * 60)


def main():
    """Main entry point for the CLI application."""
    try:
        # Print banner
        print_banner()
        
        # Parse arguments
        parser = create_parser()
        args = parser.parse_args()
        
        # Validate arguments
        if not validate_args(args):
            return 1
        
        # Setup logger
        log_file = args.log_file if hasattr(args, 'log_file') and args.log_file else 'wifi_brute.log'
        logger = setup_logger('wifi_brute_tool', log_file, args.verbose)
        
        # Execute appropriate mode
        if args.scan:
            return run_scan_mode(args, logger)
        elif args.attack:
            return run_attack_mode(args, logger)
        else:
            parser.print_help()
            return 1
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
        return 130
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
