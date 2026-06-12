# Disk Maintenance Utility 🛠️
A cross-platform Python automation tool to monitor system disk health and perform emergency cleanups when space is low.

## Features
- **Cross-Platform Support:** Works seamlessly on **Windows**, **Linux**, and **macOS**.
- **Smart Monitoring:** Uses Python's `shutil` library for high-precision disk usage calculation.
- **Automated Cleanup:** Automatically purges temporary files when disk pressure exceeds a set threshold (default 80%).
- **Safety First:** Only targets files (ignoring subdirectories) and includes error handling for "in-use" files.
- **Professional Logging:** Provides real-time console feedback using the standard `logging` library.

## Prerequisites
- **Python:** 3.6+
- **Permissions:** Administrative or Sudo privileges (required to delete system temporary files).

## How to Use
1. Clone the repository to your local machine.
2. Open your terminal or command prompt and navigate to the project folder.
3. Run the script:

### **On Linux / macOS:**
```bash
sudo python3 disk-cleanup-tool.py
```

### **On Windows:**
*Run your Command Prompt or PowerShell as **Administrator**:*
```cmd
python disk-cleanup-tool.py
```

## Configuration
You can easily adjust the cleanup sensitivity by changing the `threshold` variable in the `clean_disk()` function call (e.g., set it to `70` for more aggressive cleaning).
