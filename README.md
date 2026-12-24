# Simple Python Port Scanner

A beginner-friendly TCP port scanner built with Python's built-in `socket` library. This script checks a range of ports on a target IP or hostname to see which ones are open and listening for connections.

## ⚠️ Legal Disclaimer
**This tool is for educational purposes only.** 
Port scanning networks or devices you do not own or have explicit written permission to test is illegal in many jurisdictions and violates most ISP terms of service. Always use this script in your own isolated home lab (e.g., scanning your own Metasploitable VM).

## Features
- Simple, easy-to-read Python code for beginners.
- Uses standard TCP Connect scanning.
- Customizable port ranges.
- Built-in timeout to prevent the script from hanging on closed ports.

## How to Run
1. Make sure you have Python 3 installed.
2. Clone or download this repository.
3. Open your terminal or command prompt.
4. Run the script:
   ```bash
   python port_scanner.py
