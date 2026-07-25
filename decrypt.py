import subprocess
import sys

try:
    import pyAesCrypt
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyAesCrypt", "--break-system-packages"])
    import pyAesCrypt

with open('/usr/share/wordlists/rockyou.txt', 'r', encoding='latin-1') as f:
    for line in f:
        pw = line.strip()
        try:
            pyAesCrypt.decryptFile('name_of_file_encrypt_pyAescrypt', 'out.zip', pw)
            print(f"[+] Found password: {pw}")
            break
        except ValueError:
            continue
