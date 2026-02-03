# Python Setup Guide

This guide explains how to install and set up Python for this learning project.

## Prerequisites
- Windows OS (or adjust for other OS).
- Internet connection for downloads.

## Installing Python Using PowerShell

1. **Download the Python Installer**:
   - Open PowerShell and run the following command to download the latest Python installer (replace with the desired version if needed):
     ```
     Invoke-WebRequest -Uri "https://www.python.org/ftp/python/3.11.0/python-3.11.0-amd64.exe" -OutFile "python-installer.exe"
     ```
     Note: Check [python.org](https://www.python.org/downloads/) for the latest version URL.

2. **Run the Installer**:
   - Execute the installer with options to add Python to PATH and install for all users:
     ```
     .\python-installer.exe /quiet InstallAllUsers=1 PrependPath=1 Include_test=0
     ```
     - `/quiet`: Silent installation.
     - `InstallAllUsers=1`: Install for all users.
     - `PrependPath=1`: Add Python to PATH.
     - `Include_test=0`: Skip test suite.

3. **Verify Installation**:
   - Close and reopen PowerShell to refresh the environment.
   - Check Python version:
     ```
     python --version
     ```
     Expected output: `Python 3.x.x` (e.g., `Python 3.11.0`).

4. **Check Pip Version**:
   - Pip is installed with Python. Verify:
     ```
     pip --version
     ```
     Expected output: `pip x.x.x from C:\Python3x\Lib\site-packages\pip (python 3.x)`.

5. **Upgrade Pip (Optional)**:
   - To ensure you have the latest pip:
     ```
     python -m pip install --upgrade pip
     ```

6. **Install Essential Packages**:
   - Install common libraries for data science and general use:
     ```
     pip install pandas matplotlib seaborn numpy requests
     ```

## Troubleshooting
- If `python` command is not recognized, ensure PATH is updated or use the full path (e.g., `C:\Python311\python.exe --version`).
- For virtual environments, use `python -m venv myenv` to create one, then activate with `.\myenv\Scripts\Activate`.
- If installation fails, download manually from python.org and run the installer GUI.

## Getting Started
Once set up, run `python --version` to confirm. For learning basics, see [python_basics.md](python_basics.md).