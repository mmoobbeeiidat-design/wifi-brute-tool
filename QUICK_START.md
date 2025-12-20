# WiFi Brute Force Tool - Quick Start Guide

## ⚡ 5-Minute Quick Start

### 📦 Installation (Choose One)

```bash
# Option 1: From source (recommended for now)
cd wifi-brute-tool
pip install -e .

# Option 2: After GitHub upload
pip install git+https://github.com/mmoobbeeiidat-design/wifi-brute-tool.git

# Option 3: After PyPI upload
pip install wifi-brute-tool
```

### 🚀 Basic Usage

```bash
# Scan for networks
wifi-brute --scan

# Test your network
wifi-brute --attack --target "YourNetwork" --generate common

# Use a wordlist
wifi-brute --attack --target "YourNetwork" --wordlist passwords.txt
```

---

## 📋 Command Cheat Sheet

### Scanning

```bash
# Basic scan
wifi-brute --scan

# Scan with output
wifi-brute --scan --output networks.txt

# Verbose scan
wifi-brute --scan --verbose
```

### Attacking

```bash
# With wordlist
wifi-brute --attack --target "SSID" --wordlist pass.txt

# With generated passwords (numeric)
wifi-brute --attack --target "SSID" --generate numeric --min-length 8 --max-length 10

# With common passwords
wifi-brute --attack --target "SSID" --generate common

# With custom settings
wifi-brute --attack --target "SSID" --wordlist pass.txt --delay 2.0 --timeout 15 --verbose
```

### Options Reference

| Short | Long | Description | Example |
|-------|------|-------------|---------|
| `-s` | `--scan` | Scan networks | `wifi-brute -s` |
| `-a` | `--attack` | Attack mode | `wifi-brute -a` |
| `-t` | `--target` | Target SSID | `-t "MyNetwork"` |
| `-w` | `--wordlist` | Password file | `-w pass.txt` |
| `-g` | `--generate` | Generate passwords | `-g numeric` |
| `-d` | `--delay` | Delay (seconds) | `-d 2.0` |
| `-o` | `--output` | Output file | `-o results.txt` |
| `-v` | `--verbose` | Verbose mode | `-v` |

---

## 🐍 Python API Quick Start

```python
from wifi_brute_tool import WiFiScanner, WiFiBruteForcer, PasswordGenerator

# Scan networks
scanner = WiFiScanner()
networks = scanner.scan()
for net in networks:
    print(f"{net['ssid']}: {net['signal']}")

# Generate passwords
gen = PasswordGenerator()
passwords = gen.generate_common_patterns(1000)

# Brute force attack
brute = WiFiBruteForcer(ssid="MyNetwork", delay=1.0, verbose=True)
result = brute.start(passwords)

if result['success']:
    print(f"Found: {result['password']}")
```

---

## ⚠️ Legal Reminder

```
🚨 ONLY USE ON NETWORKS YOU OWN OR HAVE PERMISSION TO TEST
🚨 Unauthorized access is ILLEGAL
🚨 You accept FULL responsibility for your actions
```

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "netsh not found" | Windows only - ensure you're on Windows |
| "Access denied" | Run as Administrator |
| "No networks found" | Check WiFi adapter is enabled |
| Connection fails | Verify SSID is correct and in range |
| Slow performance | Increase `--delay` or reduce passwords |

---

## 📚 More Information

- **Full Documentation**: See `README.md`
- **Contributing**: See `CONTRIBUTING.md`
- **Security**: See `SECURITY.md`
- **Changes**: See `CHANGELOG.md`

---

## 🔗 Useful Links

- **Repository**: https://github.com/mmoobbeeiidat-design/wifi-brute-tool
- **Issues**: https://github.com/mmoobbeeiidat-design/wifi-brute-tool/issues
- **Discussions**: https://github.com/mmoobbeeiidat-design/wifi-brute-tool/discussions

---

## 📞 Getting Help

```bash
# Show help
wifi-brute --help

# Show version
wifi-brute --version
```

**Questions?** Open a GitHub Discussion or Issue

---

**Happy (Legal & Ethical) Testing! 🔒**
