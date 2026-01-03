# Afawzy - Android Security Testing Framework

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

A legitimate Android security testing framework designed for authorized penetration testing and security research.

## ⚠️ Legal Disclaimer

**FOR AUTHORIZED SECURITY TESTING ONLY**

This tool is intended for security professionals, researchers, and authorized testers to assess Android device security with explicit permission. Unauthorized use is illegal and unethical.

By using this tool, you agree to:
- Only test devices you own or have written permission to test
- Comply with all applicable laws and regulations
- Accept full responsibility for your actions
- Use the tool ethically and responsibly

The authors assume no liability for misuse of this tool.

## 🎯 Features

- **Device Information Gathering**: Retrieve detailed device specifications and configuration
- **Security Assessment**: Analyze security settings and potential vulnerabilities
- **Package Analysis**: List and inspect installed applications
- **Report Generation**: Create comprehensive security assessment reports
- **ADB Integration**: Seamless integration with Android Debug Bridge
- **Ethical Framework**: Built-in legal disclaimers and ethical guidelines

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Android SDK Platform-Tools (ADB)
- Android device with USB debugging enabled
- Written authorization to test the device

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/abdallahfawzy21-cmd/Afawzy.git
cd Afawzy
```

2. **Make the script executable**:
```bash
chmod +x afawzy.py
```

3. **Install ADB** (if not already installed):

**Linux/macOS**:
```bash
# Ubuntu/Debian
sudo apt-get install android-tools-adb

# macOS (Homebrew)
brew install android-platform-tools
```

**Windows**:
Download from [Android Developer Website](https://developer.android.com/studio/releases/platform-tools)

4. **Enable USB debugging on your Android device**:
   - Go to Settings > About Phone
   - Tap "Build Number" 7 times to enable Developer Options
   - Go to Settings > Developer Options
   - Enable "USB Debugging"

### Basic Usage

**Display device information**:
```bash
python3 afawzy.py --info
```

**Run security scan**:
```bash
python3 afawzy.py --scan
```

**List installed packages**:
```bash
python3 afawzy.py --packages
```

**Generate security report**:
```bash
python3 afawzy.py --report security_assessment.md
```

**Full assessment**:
```bash
python3 afawzy.py --info --scan --report full_report.md
```

## 📋 Features Overview

### Device Information
- Manufacturer and model
- Android version and SDK level
- Security patch level
- Device serial number

### Security Checks
- USB debugging status
- ADB over WiFi configuration
- Developer options status
- Unknown sources setting
- Screen lock configuration
- Debugging features analysis

### Package Analysis
- List all installed applications
- Identify system vs user apps
- Package name enumeration

### Report Generation
- Markdown-formatted reports
- Timestamp and device details
- Security findings summary
- Recommendations

## 📚 Documentation

For detailed documentation, see [USAGE.md](USAGE.md)

Topics covered:
- Complete installation guide
- Detailed usage examples
- Security best practices
- Troubleshooting guide
- Legal and ethical considerations
- Contributing guidelines

## 🔍 Example Output

```
╔═══════════════════════════════════════════════════════════════╗
║                    AFAWZY v1.0.0                              ║
║          Android Security Testing Framework                   ║
╚═══════════════════════════════════════════════════════════════╝

⚠️  FOR AUTHORIZED SECURITY TESTING ONLY ⚠️

[✓] ADB is available
[✓] Device connected

Device Information:
──────────────────────────────────────────────────
Manufacturer:     Google
Model:            Pixel 6
Android Version:  13
SDK Version:      33
Security Patch:   2024-01-05
──────────────────────────────────────────────────

[*] Checking security settings...

[!] USB Debugging: ENABLED (Potential Security Risk)
[✓] ADB over WiFi: Secure
[✓] Unknown Sources: Secure
[✓] Screen lock: Configured

[✓] Operations completed
```

## 🛠️ Command Reference

```
usage: afawzy.py [-h] [-s] [-i] [-p] [-r FILE] [--skip-disclaimer]

Options:
  -h, --help            Show help message and exit
  -s, --scan            Perform basic security scan
  -i, --info            Display device information
  -p, --packages        List installed packages
  -r FILE, --report FILE
                        Generate security report to file
  --skip-disclaimer     Skip legal disclaimer (for automated testing)
```

## 🔒 Security Best Practices

### For Security Testers
1. Always obtain written authorization before testing
2. Document all testing activities
3. Stay within the agreed scope
4. Report findings responsibly
5. Protect discovered sensitive information

### For Device Owners
1. Disable USB debugging when not in use
2. Keep Android OS and apps updated
3. Use strong screen locks
4. Review app permissions regularly
5. Only install apps from trusted sources
6. Enable device encryption
7. Regular backups

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please ensure your code:
- Follows Python best practices
- Includes appropriate comments
- Updates documentation as needed
- Respects ethical guidelines

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚖️ Legal Notice

This tool is provided for educational and authorized security testing purposes only. Users must:

- Obtain explicit written permission before testing any device
- Comply with all applicable local, state, and federal laws
- Use the tool responsibly and ethically
- Accept full legal responsibility for their actions

Unauthorized access to computer systems and devices is illegal. The authors and contributors of this project:
- Do not condone illegal activities
- Are not responsible for misuse of this tool
- Assume no liability for any damages or legal issues arising from use

**USE AT YOUR OWN RISK**

## 👥 Authors

- Initial work - [abdallahfawzy21-cmd](https://github.com/abdallahfawzy21-cmd)

## 🙏 Acknowledgments

- Android Open Source Project
- Security research community
- Ethical hacking community
- All contributors and testers

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the [USAGE.md](USAGE.md) documentation
- Review existing issues for solutions

---

**Remember: With great power comes great responsibility. Use this tool ethically and legally.**

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

Made with ❤️ for the security research community
