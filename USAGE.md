# Afawzy - Usage Guide

## Table of Contents
- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Basic Usage](#basic-usage)
- [Advanced Features](#advanced-features)
- [Examples](#examples)
- [Security Best Practices](#security-best-practices)
- [Troubleshooting](#troubleshooting)

## Overview

Afawzy is a legitimate Android security testing framework designed for authorized penetration testing and security research. It provides tools to assess Android device security configurations, identify potential vulnerabilities, and generate security reports.

**⚠️ WARNING: This tool must only be used on devices you own or have explicit written permission to test.**

## Prerequisites

### Required Software
- Python 3.7 or higher
- Android Debug Bridge (ADB) from Android SDK Platform-Tools
- USB cable for device connection

### Required Permissions
- Written authorization to test the target device
- Compliance with applicable laws and regulations
- Understanding of ethical hacking principles

## Installation

### 1. Install Python Dependencies

```bash
# No external dependencies required - uses Python standard library only
```

### 2. Install Android SDK Platform-Tools

#### Linux/macOS:
```bash
# Download from: https://developer.android.com/studio/releases/platform-tools
wget https://dl.google.com/android/repository/platform-tools-latest-linux.zip
unzip platform-tools-latest-linux.zip
export PATH=$PATH:$PWD/platform-tools
```

#### Windows:
1. Download from: https://developer.android.com/studio/releases/platform-tools
2. Extract the ZIP file
3. Add the platform-tools directory to your PATH

### 3. Make the Script Executable

```bash
chmod +x afawzy.py
```

### 4. Enable USB Debugging on Android Device

1. Go to **Settings** > **About Phone**
2. Tap **Build Number** 7 times to enable Developer Options
3. Go to **Settings** > **Developer Options**
4. Enable **USB Debugging**
5. Connect device via USB and authorize the computer

## Basic Usage

### Display Device Information

```bash
python3 afawzy.py --info
```

Shows basic device information including:
- Manufacturer and model
- Android version
- SDK version
- Security patch level

### Perform Security Scan

```bash
python3 afawzy.py --scan
```

Checks for:
- ADB over WiFi status
- USB debugging configuration
- Developer options status
- Unknown sources setting
- Screen lock configuration
- Debugging features

### List Installed Packages

```bash
python3 afawzy.py --packages
```

Lists all installed applications on the device.

### Generate Security Report

```bash
python3 afawzy.py --report security_report.md
```

Creates a comprehensive security assessment report in Markdown format.

## Advanced Features

### Combine Multiple Operations

```bash
python3 afawzy.py --info --scan --report full_assessment.md
```

### Skip Legal Disclaimer (Automated Testing)

```bash
python3 afawzy.py --skip-disclaimer --scan
```

**Note**: Only use this flag if you've already reviewed and accepted the legal terms.

## Examples

### Example 1: Quick Security Check

```bash
# Connect device and perform quick security scan
python3 afawzy.py --scan
```

**Expected Output:**
```
╔═══════════════════════════════════════════════════════════════╗
║                  AFAWZY v1.0.0                                ║
╚═══════════════════════════════════════════════════════════════╝

[✓] ADB is available
[✓] Device connected

[*] Checking security settings...

[✓] ADB over WiFi: Secure
[!] USB Debugging: ENABLED (Potential Security Risk)
[✓] Unknown Sources: Secure
```

### Example 2: Full Assessment with Report

```bash
# Perform comprehensive assessment
python3 afawzy.py --info --scan --packages --report assessment_2024.md
```

### Example 3: Device Information Only

```bash
# Get device details without security checks
python3 afawzy.py --info
```

## Security Best Practices

### For Testers

1. **Authorization**: Always obtain written permission before testing
2. **Documentation**: Keep detailed records of all testing activities
3. **Scope**: Stay within the agreed-upon scope of testing
4. **Reporting**: Report findings responsibly to device owners
5. **Data Protection**: Handle any discovered data with confidentiality

### For Device Owners

1. **Disable USB Debugging**: Turn off when not actively developing
2. **Keep Updated**: Install security patches promptly
3. **Strong Authentication**: Use PIN, password, or biometric locks
4. **App Permissions**: Review and limit app permissions
5. **Trusted Sources**: Only install apps from Google Play Store
6. **Network Security**: Avoid untrusted WiFi networks
7. **Encryption**: Enable device encryption
8. **Backup**: Regularly backup important data

## Troubleshooting

### ADB Not Found

**Problem**: `[✗] ADB is not installed`

**Solution**:
```bash
# Install Android SDK Platform-Tools
# Add to PATH
export PATH=$PATH:/path/to/platform-tools
```

### Device Not Detected

**Problem**: `[!] No device connected`

**Solutions**:
1. Check USB cable connection
2. Enable USB debugging on device
3. Authorize computer on device when prompted
4. Try different USB port
5. Check device with: `adb devices`

### Permission Denied

**Problem**: `adb: insufficient permissions for device`

**Solution (Linux)**:
```bash
# Add udev rules for Android devices
sudo usermod -aG plugdev $USER
# Restart ADB server
adb kill-server
adb start-server
```

### Multiple Devices

**Problem**: Multiple devices connected

**Solution**:
```bash
# List devices
adb devices
# Specify device
adb -s DEVICE_SERIAL shell
```

### Command Timeout

**Problem**: Commands timing out

**Solutions**:
1. Check USB connection stability
2. Restart ADB: `adb kill-server && adb start-server`
3. Restart device
4. Try different USB cable

## Command Reference

```
usage: afawzy.py [-h] [-s] [-i] [-p] [-r FILE] [--skip-disclaimer]

Afawzy - Android Security Testing Framework

options:
  -h, --help            show this help message and exit
  -s, --scan            Perform basic security scan
  -i, --info            Display device information
  -p, --packages        List installed packages
  -r FILE, --report FILE
                        Generate security report to file
  --skip-disclaimer     Skip legal disclaimer (for automated testing)
```

## Legal and Ethical Considerations

### Legal Requirements

- Obtain explicit written authorization before testing
- Comply with local, state, and federal laws
- Respect privacy and data protection regulations
- Do not exceed authorized scope of testing

### Ethical Guidelines

- Test only devices you own or have permission to test
- Report vulnerabilities responsibly
- Protect any sensitive information discovered
- Do not exploit vulnerabilities for personal gain
- Follow responsible disclosure practices

### Liability

The authors of this tool assume no liability for:
- Unauthorized use or misuse
- Legal consequences of improper use
- Damage to devices or data
- Privacy violations
- Any other negative outcomes

**Users are solely responsible for their actions.**

## Support and Contribution

### Reporting Issues

If you encounter bugs or have feature requests, please:
1. Check existing documentation
2. Search for similar issues
3. Create a detailed issue report including:
   - Python version
   - ADB version
   - Android version
   - Steps to reproduce
   - Expected vs actual behavior

### Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Follow coding standards
4. Add tests for new features
5. Update documentation
6. Submit a pull request

## Disclaimer

This tool is provided "as is" without warranty of any kind. Use at your own risk.

---

**Remember: With great power comes great responsibility. Use this tool ethically and legally.**
