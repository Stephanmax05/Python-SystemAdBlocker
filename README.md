# 🛡️ System-Wide Ad Blocker (Python)

A lightweight Python automation tool designed to block advertisements and trackers across the entire Windows operating system by managing the hosts file.

## 🚀 Features
- *System-Wide Blocking:* Works across all browsers and desktop applications (Spotify, etc.).
- *Local Redirection:* Redirects ad domain requests to 127.0.0.1 (localhost).
- *Session Logging:* Generates a timestamped log of blocked domains for monitoring.

## 🛠️ Requirements
- Python 3.x
- *Administrator Privileges* (Required to modify system files)

## 📖 How to Use
1. Run VS Code or your Terminal as *Administrator*.
2. Add domains you wish to block to the websites.txt file.
3. Execute the script: python blocker.py

## ⚠️ Disclaimer
This tool is for educational purposes. It demonstrates how DNS redirection works at the OS level.
