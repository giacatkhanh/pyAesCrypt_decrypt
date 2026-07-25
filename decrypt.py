import subprocess
import sys
import os
 
# Tự cài pyAesCrypt nếu chưa có
try:
    import pyAesCrypt
except ImportError:
    print("[*] pyAesCrypt chưa được cài, đang cài đặt...")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "pyAesCrypt", "--break-system-packages"]
    )
    import pyAesCrypt
 
 
def crack(input_file: str, output_file: str, wordlist: str) -> str | None:
    if not os.path.isfile(input_file):
        print(f"[-] Không tìm thấy file: {input_file}")
        return None
    if not os.path.isfile(wordlist):
        print(f"[-] Không tìm thấy wordlist: {wordlist}")
        return None
 
    total_lines = sum(1 for _ in open(wordlist, "r", encoding="latin-1"))
 
    with open(wordlist, "r", encoding="latin-1") as f:
        for i, line in enumerate(f, start=1):
            pw = line.strip()
            if not pw:
                continue
 
            percent = (i / total_lines) * 100
            sys.stdout.write(f"\r[*] Đang thử: {i}/{total_lines} ({percent:.1f}%)")
            sys.stdout.flush()
 
            try:
                pyAesCrypt.decryptFile(input_file, output_file, pw)
                sys.stdout.write("\r" + " " * 60 + "\r")  # xóa dòng progress
                print(f"[+] Tìm thấy password: {pw}")
                return pw
            except ValueError:
                continue
 
    sys.stdout.write("\r" + " " * 60 + "\r")
    print("[-] Không tìm thấy password trong wordlist.")
    return None
 
 
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Cách dùng: python3 sky.py <file.aes> [output_file] [wordlist]")
        sys.exit(1)
 
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "out.bin"
    wordlist = sys.argv[3] if len(sys.argv) > 3 else "/usr/share/wordlists/rockyou.txt"
 
    found_pw = crack(input_file, output_file, wordlist)
 
    if found_pw:
        print(f"[+] File đã giải mã: {output_file}")
