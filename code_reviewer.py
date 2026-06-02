import re
import os

def print_header():
    print("=" * 65)
    print("      CODEALPHA CYBER SECURITY: SECURE CODING REVIEW TOOL     ")
    print("=" * 65 + "\n")

def scan_file(file_path):
    if not os.path.exists(file_path):
        print(f"[-] Error: File '{file_path}' not found.")
        return

    print_header()
    print(f"[*] Scanning file for security vulnerabilities: {file_path}\n")
    
    # Security Flaw Patterns
    vulnerabilities = {
        "Hardcoded Secret/Password": r'(password|passwd|secret|key|token)\s*=\s*[\'"][^\'"]+[\'"]',
        "Insecure Input (SQL Injection Risk)": r'input\s*\(.*\)\s*\+\s*.*SELECT',
        "Dangerous Exec Function": r'\b(eval|exec|os\.system)\(',
        "MD5/SHA1 Weak Hashing": r'\b(md5|sha1)\('
    }

    issues_found = 0

    with open(file_path, 'r') as file:
        lines = file.readlines()

    for line_num, line in enumerate(lines, 1):
        clean_line = line.strip()
        for flaw_name, pattern in vulnerabilities.items():
            if re.search(pattern, clean_line, re.IGNORECASE):
                print(f"[!] ALERT: {flaw_name} detected!")
                print(f"    Line {line_num}: {clean_line}\n")
                issues_found += 1

    print("=" * 65)
    print(f"[#] SCAN COMPLETE. Total Vulnerabilities Found: {issues_found}")
    print("=" * 65)

if __name__ == "__main__":
    # Create a quick dummy vulnerable file to test our scanner
    vulnerable_code = '''
# Test File with Flaws
db_password = "SuperSecretPassword123"
user_input = input("Enter ID: ")
query = "SELECT * FROM users WHERE id = " + user_input
eval("print(" + user_input + ")")
    '''
    with open("test_target.py", "w") as f:
        f.write(vulnerable_code.strip())

    # Run the scan on the test file
    scan_file("test_target.py")
