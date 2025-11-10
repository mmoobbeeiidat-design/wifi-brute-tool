"""
WiFi network scanner module.

This module provides functionality for scanning and detecting available
WiFi networks on Windows systems using the netsh command.
"""

import subprocess
import re
from typing import List, Dict, Optional


class WiFiScanner:
    """
    WiFi network scanner for detecting available wireless networks.
    
    This class uses Windows netsh command to scan for WiFi networks
    and parse the results into structured data.
    """
    
    def __init__(self):
        """Initialize the WiFi scanner."""
        self.networks = []
    
    def scan(self) -> List[Dict[str, str]]:
        """
        Scan for available WiFi networks.
        
        Returns:
            List[Dict[str, str]]: List of detected networks with their properties.
                Each dict contains: 'ssid', 'signal', 'security'
                
        Example:
            >>> scanner = WiFiScanner()
            >>> networks = scanner.scan()
            >>> for net in networks:
            ...     print(f"{net['ssid']}: {net['signal']}")
        """
        self.networks = []
        
        try:
            # Execute netsh command to scan WiFi networks
            result = subprocess.run(
                ['netsh', 'wlan', 'show', 'networks', 'mode=bssid'],
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='ignore',
                timeout=30
            )
            
            if result.returncode != 0:
                return self.networks
            
            # Parse the output
            self._parse_networks(result.stdout)
            
        except subprocess.TimeoutExpired:
            pass
        except FileNotFoundError:
            # netsh not available (not on Windows or not in PATH)
            pass
        except Exception:
            pass
        
        return self.networks
    
    def _parse_networks(self, output: str) -> None:
        """
        Parse netsh output to extract network information.
        
        Args:
            output: Raw output from netsh command
        """
        current_network = {}
        
        for line in output.split('\n'):
            line = line.strip()
            
            # Match SSID
            if line.startswith('SSID'):
                # Save previous network if exists
                if current_network and 'ssid' in current_network:
                    self.networks.append(current_network.copy())
                
                # Extract SSID (format: "SSID 1 : NetworkName")
                match = re.search(r'SSID\s+\d+\s*:\s*(.+)', line)
                if match:
                    ssid = match.group(1).strip()
                    if ssid:  # Only add non-empty SSIDs
                        current_network = {'ssid': ssid}
            
            # Match Signal strength
            elif 'Signal' in line and current_network:
                match = re.search(r'(\d+)%', line)
                if match:
                    signal_percent = match.group(1)
                    current_network['signal'] = f"{signal_percent}%"
            
            # Match Authentication/Security type
            elif 'Authentication' in line and current_network:
                match = re.search(r'Authentication\s*:\s*(.+)', line)
                if match:
                    auth_type = match.group(1).strip()
                    current_network['security'] = auth_type
        
        # Add the last network
        if current_network and 'ssid' in current_network:
            self.networks.append(current_network)
    
    def get_network_by_ssid(self, ssid: str) -> Optional[Dict[str, str]]:
        """
        Get network information by SSID.
        
        Args:
            ssid: Network SSID to search for
            
        Returns:
            Optional[Dict[str, str]]: Network information dict or None if not found
        """
        for network in self.networks:
            if network.get('ssid', '').lower() == ssid.lower():
                return network
        return None
    
    def refresh(self) -> List[Dict[str, str]]:
        """
        Refresh the network list by performing a new scan.
        
        Returns:
            List[Dict[str, str]]: Updated list of networks
        """
        return self.scan()
