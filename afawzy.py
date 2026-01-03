#!/usr/bin/env python3
"""
Afawzy - Android Security Testing Framework
============================================

A legitimate Android security testing framework for authorized penetration 
testing and security research.

LEGAL DISCLAIMER:
This tool is intended for authorized security testing and research purposes only.
Unauthorized access to devices, networks, or systems is illegal. Users must:
- Have explicit written permission to test target devices
- Comply with all applicable laws and regulations
- Use this tool ethically and responsibly
- Accept full responsibility for their actions

The authors assume no liability for misuse of this tool.
"""

import sys
import os
import argparse
import subprocess
from datetime import datetime
from typing import List, Dict, Optional

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class AndroidSecurityFramework:
    """Main framework class for Android security testing"""
    
    def __init__(self):
        self.version = "1.0.0"
        self.adb_available = False
        self.device_connected = False
        self.device_info = {}
        
    def banner(self):
        """Display framework banner"""
        banner_text = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║     █████╗ ███████╗ █████╗ ██╗    ██╗███████╗██╗   ██╗     ║
║    ██╔══██╗██╔════╝██╔══██╗██║    ██║╚══███╔╝╚██╗ ██╔╝     ║
║    ███████║█████╗  ███████║██║ █╗ ██║  ███╔╝  ╚████╔╝      ║
║    ██╔══██║██╔══╝  ██╔══██║██║███╗██║ ███╔╝    ╚██╔╝       ║
║    ██║  ██║██║     ██║  ██║╚███╔███╔╝███████╗   ██║        ║
║    ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝ ╚══╝╚══╝ ╚══════╝   ╚═╝        ║
║                                                               ║
║          Android Security Testing Framework v{self.version}          ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
{Colors.END}
{Colors.YELLOW}⚠️  FOR AUTHORIZED SECURITY TESTING ONLY ⚠️{Colors.END}
        """
        print(banner_text)
    
    def check_adb(self) -> bool:
        """Check if ADB is available"""
        try:
            result = subprocess.run(['adb', 'version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            self.adb_available = result.returncode == 0
            if self.adb_available:
                print(f"{Colors.GREEN}[✓] ADB is available{Colors.END}")
            else:
                print(f"{Colors.RED}[✗] ADB is not available{Colors.END}")
            return self.adb_available
        except (subprocess.TimeoutExpired, FileNotFoundError):
            print(f"{Colors.RED}[✗] ADB is not installed{Colors.END}")
            print(f"{Colors.YELLOW}[!] Install ADB from Android SDK Platform-Tools{Colors.END}")
            return False
    
    def check_device_connection(self) -> bool:
        """Check if an Android device is connected"""
        if not self.adb_available:
            return False
            
        try:
            result = subprocess.run(['adb', 'devices'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            lines = result.stdout.strip().split('\n')
            devices = [line for line in lines[1:] if line.strip() and 'device' in line]
            
            self.device_connected = len(devices) > 0
            if self.device_connected:
                print(f"{Colors.GREEN}[✓] Device connected{Colors.END}")
                return True
            else:
                print(f"{Colors.YELLOW}[!] No device connected{Colors.END}")
                print(f"{Colors.YELLOW}[!] Connect an Android device via USB and enable USB debugging{Colors.END}")
                return False
        except subprocess.TimeoutExpired:
            print(f"{Colors.RED}[✗] ADB command timed out{Colors.END}")
            return False
    
    def get_device_info(self) -> Dict[str, str]:
        """Retrieve device information"""
        if not self.device_connected:
            return {}
        
        info = {}
        commands = {
            'manufacturer': 'ro.product.manufacturer',
            'model': 'ro.product.model',
            'android_version': 'ro.build.version.release',
            'sdk_version': 'ro.build.version.sdk',
            'security_patch': 'ro.build.version.security_patch',
            'serial': 'ro.serialno'
        }
        
        print(f"\n{Colors.CYAN}[*] Gathering device information...{Colors.END}")
        
        for key, prop in commands.items():
            try:
                result = subprocess.run(['adb', 'shell', 'getprop', prop],
                                      capture_output=True,
                                      text=True,
                                      timeout=5)
                if result.returncode == 0:
                    info[key] = result.stdout.strip()
            except subprocess.TimeoutExpired:
                info[key] = "Unknown"
        
        self.device_info = info
        return info
    
    def display_device_info(self):
        """Display device information"""
        if not self.device_info:
            return
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}Device Information:{Colors.END}")
        print(f"{'─' * 50}")
        print(f"Manufacturer:     {self.device_info.get('manufacturer', 'Unknown')}")
        print(f"Model:            {self.device_info.get('model', 'Unknown')}")
        print(f"Android Version:  {self.device_info.get('android_version', 'Unknown')}")
        print(f"SDK Version:      {self.device_info.get('sdk_version', 'Unknown')}")
        print(f"Security Patch:   {self.device_info.get('security_patch', 'Unknown')}")
        print(f"{'─' * 50}\n")
    
    def list_installed_packages(self):
        """List all installed packages"""
        if not self.device_connected:
            print(f"{Colors.RED}[✗] No device connected{Colors.END}")
            return
        
        print(f"\n{Colors.CYAN}[*] Retrieving installed packages...{Colors.END}")
        
        try:
            result = subprocess.run(['adb', 'shell', 'pm', 'list', 'packages'],
                                  capture_output=True,
                                  text=True,
                                  timeout=10)
            if result.returncode == 0:
                packages = result.stdout.strip().split('\n')
                print(f"\n{Colors.GREEN}[✓] Found {len(packages)} installed packages{Colors.END}\n")
                for package in sorted(packages):
                    print(f"  {package.replace('package:', '')}")
        except subprocess.TimeoutExpired:
            print(f"{Colors.RED}[✗] Command timed out{Colors.END}")
    
    def check_security_settings(self):
        """Check various security settings"""
        if not self.device_connected:
            print(f"{Colors.RED}[✗] No device connected{Colors.END}")
            return
        
        print(f"\n{Colors.CYAN}[*] Checking security settings...{Colors.END}\n")
        
        security_checks = {
            'ADB over WiFi': ('service.adb.tcp.port', '-1'),
            'USB Debugging': ('persist.sys.usb.config', 'adb'),
            'Developer Options': ('development_settings_enabled', '0'),
            'Unknown Sources': ('install_non_market_apps', '0'),
        }
        
        for check_name, (prop, unsafe_value) in security_checks.items():
            try:
                if 'persist' in prop or 'service' in prop:
                    result = subprocess.run(['adb', 'shell', 'getprop', prop],
                                          capture_output=True,
                                          text=True,
                                          timeout=5)
                else:
                    result = subprocess.run(['adb', 'shell', 'settings', 'get', 'global', prop],
                                          capture_output=True,
                                          text=True,
                                          timeout=5)
                
                if result.returncode == 0:
                    value = result.stdout.strip()
                    if value and value != 'null' and unsafe_value in value:
                        print(f"{Colors.YELLOW}[!] {check_name}: ENABLED (Potential Security Risk){Colors.END}")
                    else:
                        print(f"{Colors.GREEN}[✓] {check_name}: Secure{Colors.END}")
            except subprocess.TimeoutExpired:
                print(f"{Colors.YELLOW}[!] {check_name}: Unable to check{Colors.END}")
    
    def check_screen_lock(self):
        """Check if screen lock is configured"""
        if not self.device_connected:
            print(f"{Colors.RED}[✗] No device connected{Colors.END}")
            return
        
        print(f"\n{Colors.CYAN}[*] Checking screen lock configuration...{Colors.END}\n")
        
        try:
            result = subprocess.run(['adb', 'shell', 'dumpsys', 'trust'],
                                  capture_output=True,
                                  text=True,
                                  timeout=10)
            
            if result.returncode == 0 and 'Enabled' in result.stdout:
                print(f"{Colors.GREEN}[✓] Screen lock appears to be configured{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] Screen lock may not be configured{Colors.END}")
        except subprocess.TimeoutExpired:
            print(f"{Colors.YELLOW}[!] Unable to check screen lock{Colors.END}")
    
    def scan_for_debugging_features(self):
        """Scan for potentially insecure debugging features"""
        if not self.device_connected:
            print(f"{Colors.RED}[✗] No device connected{Colors.END}")
            return
        
        print(f"\n{Colors.CYAN}[*] Scanning for debugging features...{Colors.END}\n")
        
        debug_props = [
            'ro.debuggable',
            'ro.secure',
            'persist.service.adb.enable',
            'service.adb.root'
        ]
        
        for prop in debug_props:
            try:
                result = subprocess.run(['adb', 'shell', 'getprop', prop],
                                      capture_output=True,
                                      text=True,
                                      timeout=5)
                if result.returncode == 0:
                    value = result.stdout.strip()
                    if value:
                        status = Colors.YELLOW if value == '1' else Colors.GREEN
                        print(f"{status}[*] {prop}: {value}{Colors.END}")
            except subprocess.TimeoutExpired:
                pass
    
    def generate_report(self, output_file: str):
        """Generate a security assessment report"""
        if not self.device_info:
            print(f"{Colors.RED}[✗] No device information available{Colors.END}")
            return
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        report = f"""
# Android Security Assessment Report
Generated: {timestamp}

## Device Information
- Manufacturer: {self.device_info.get('manufacturer', 'Unknown')}
- Model: {self.device_info.get('model', 'Unknown')}
- Android Version: {self.device_info.get('android_version', 'Unknown')}
- SDK Version: {self.device_info.get('sdk_version', 'Unknown')}
- Security Patch: {self.device_info.get('security_patch', 'Unknown')}

## Assessment Summary
This report contains findings from an authorized security assessment.

### Recommendations
1. Ensure USB debugging is disabled when not in use
2. Keep Android OS and security patches up to date
3. Only install apps from trusted sources
4. Use a strong screen lock (PIN, password, or biometric)
5. Review app permissions regularly
6. Avoid connecting to untrusted WiFi networks
7. Enable encryption if not already enabled
8. Regularly backup important data

### Disclaimer
This assessment was conducted using authorized security testing tools.
All findings should be reviewed by qualified security professionals.

---
Generated by Afawzy Android Security Testing Framework v{self.version}
"""
        
        try:
            with open(output_file, 'w') as f:
                f.write(report)
            print(f"{Colors.GREEN}[✓] Report saved to: {output_file}{Colors.END}")
        except IOError as e:
            print(f"{Colors.RED}[✗] Failed to save report: {e}{Colors.END}")

def show_legal_disclaimer():
    """Display legal disclaimer and get user acknowledgment"""
    disclaimer = f"""
{Colors.RED}{Colors.BOLD}
╔══════════════════════════════════════════════════════════════════╗
║                        LEGAL DISCLAIMER                          ║
╚══════════════════════════════════════════════════════════════════╝
{Colors.END}
{Colors.YELLOW}
This tool is provided for AUTHORIZED security testing and research ONLY.

By using this tool, you acknowledge that:

1. You have EXPLICIT WRITTEN PERMISSION to test the target device
2. Unauthorized access to devices or systems is ILLEGAL
3. You will comply with ALL applicable laws and regulations
4. You accept FULL RESPONSIBILITY for your actions
5. The authors assume NO LIABILITY for misuse of this tool

Unauthorized use may result in:
- Criminal prosecution
- Civil lawsuits
- Financial penalties
- Imprisonment

{Colors.RED}USE AT YOUR OWN RISK{Colors.END}
    """
    print(disclaimer)
    
    response = input(f"\n{Colors.BOLD}Do you accept these terms? (yes/no): {Colors.END}").strip().lower()
    
    if response != 'yes':
        print(f"\n{Colors.RED}Terms not accepted. Exiting.{Colors.END}")
        sys.exit(0)
    
    print(f"{Colors.GREEN}\n[✓] Terms accepted. Proceeding...{Colors.END}\n")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Afawzy - Android Security Testing Framework',
        epilog='For authorized security testing only!'
    )
    
    parser.add_argument('-s', '--scan', action='store_true',
                       help='Perform basic security scan')
    parser.add_argument('-i', '--info', action='store_true',
                       help='Display device information')
    parser.add_argument('-p', '--packages', action='store_true',
                       help='List installed packages')
    parser.add_argument('-r', '--report', metavar='FILE',
                       help='Generate security report to file')
    parser.add_argument('--skip-disclaimer', action='store_true',
                       help='Skip legal disclaimer (for automated testing)')
    
    args = parser.parse_args()
    
    # Initialize framework
    framework = AndroidSecurityFramework()
    framework.banner()
    
    # Show legal disclaimer
    if not args.skip_disclaimer:
        show_legal_disclaimer()
    
    # Check prerequisites
    print(f"{Colors.CYAN}[*] Checking prerequisites...{Colors.END}\n")
    if not framework.check_adb():
        sys.exit(1)
    
    if not framework.check_device_connection():
        sys.exit(1)
    
    # Get device information
    framework.get_device_info()
    
    # Execute requested operations
    if args.info or not any([args.scan, args.packages, args.report]):
        framework.display_device_info()
    
    if args.scan:
        framework.check_security_settings()
        framework.check_screen_lock()
        framework.scan_for_debugging_features()
    
    if args.packages:
        framework.list_installed_packages()
    
    if args.report:
        framework.generate_report(args.report)
    
    print(f"\n{Colors.GREEN}[✓] Operations completed{Colors.END}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}[!] Operation cancelled by user{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}[✗] Error: {e}{Colors.END}")
        sys.exit(1)
