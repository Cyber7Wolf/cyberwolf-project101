#!/usr/bin/env python3
"""
🐺 PROJECT 101 ULTIMATE - Complete Cybersecurity Platform
"""

import os
import json
import time
import subprocess
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()
VERSION = "7.0.0"
BRANDING = {'name': 'CyberWolf', 'emoji': '🐺', 'tagline': 'The Wolf Watches. The Wolf Protects.'}

class Project101:
    def __init__(self):
        self.setup_dirs()
    
    def setup_dirs(self):
        for d in ['reports', 'training', 'captured']:
            os.makedirs(d, exist_ok=True)
    
    def show_banner(self):
        console.print(f"""
╔══════════════════════════════════════════════════════════════════╗
║        {BRANDING['emoji']} CYBERWOLF PROJECT 101 ULTIMATE {BRANDING['emoji']}         ║
║              {BRANDING['tagline']}              ║
║                         v{VERSION}                         ║
╚══════════════════════════════════════════════════════════════════╝
        """, style="bold green")
    
    def ai_chat(self):
        console.print("\n[bold green]🤖 AI SECURITY ASSISTANT[/]\n")
        console.print("[dim]Ask about: wifi, mobile, web, passwords | Type 'exit' to quit[/]\n")
        
        while True:
            q = input("You: ")
            if q.lower() in ['exit', 'quit']:
                break
            
            if 'wifi' in q.lower():
                console.print("""
[green]🤖 AI: WIFI HACKING

Commands:
  sudo airmon-ng start wlan0
  sudo airodump-ng wlan0mon
  sudo aireplay-ng -0 5 -a [BSSID] wlan0mon
  aircrack-ng -w wordlist.txt capture-01.cap

Without wordlist: reaver -i wlan0mon -b [BSSID] -K 1
[/]""")
            elif 'mobile' in q.lower() or 'android' in q.lower():
                console.print("""
[green]🤖 AI: MOBILE TESTING

Android:
  adb devices
  adb install app.apk
  apktool d app.apk
  jadx -d output app.apk

iOS:
  ipatool download --bundle-id com.example.app
  otool -L Payload/App.app/App
[/]""")
            elif 'web' in q.lower() or 'sql' in q.lower():
                console.print("""
[green]🤖 AI: WEB HACKING

SQL Injection:
  sqlmap -u "http://target.com/page?id=1" --dbs

XSS:
  <script>alert('XSS')</script>

Tools:
  nmap, nikto, dirb, gobuster, burpsuite
[/]""")
            elif 'password' in q.lower() or 'hash' in q.lower():
                console.print("""
[green]🤖 AI: PASSWORD CRACKING

Hashcat:
  hashcat -m 1000 -a 0 hash.txt rockyou.txt
  hashcat -m 1000 -a 3 hash.txt ?d?d?d?d?d?d?d?d

John the Ripper:
  john hash.txt
  john --show hash.txt
[/]""")
            else:
                console.print("""
[green]🤖 AI: I can help with:
- WiFi hacking (wifi)
- Mobile testing (mobile)
- Web hacking (web)
- Password cracking (password)

Type: wifi, mobile, web, or password
[/]""")
        
        console.print("[yellow]🤖 AI: Goodbye! Stay ethical![/]")
    
    def wifi_toolkit(self):
        console.print("\n[bold cyan]📡 WIFI HACKING TOOLKIT[/]\n")
        console.print("1. Scan Networks")
        console.print("2. Capture Handshake")
        console.print("3. Crack with Wordlist")
        console.print("4. Back")
        
        choice = input("\nChoice: ")
        if choice == '1':
            os.system("sudo airmon-ng start wlan0 2>/dev/null")
            os.system("sudo airodump-ng wlan0mon")
        elif choice == '2':
            bssid = input("BSSID: ")
            ch = input("Channel: ")
            os.system(f"sudo airodump-ng -c {ch} --bssid {bssid} -w capture wlan0mon")
        elif choice == '3':
            cap = input("CAP file: ")
            os.system(f"sudo aircrack-ng -w /usr/share/wordlists/rockyou.txt {cap}")
        input("\nPress Enter...")
    
    def mobile_toolkit(self):
        console.print("\n[bold cyan]📱 MOBILE TESTING TOOLKIT[/]\n")
        console.print("1. List Devices")
        console.print("2. Install APK")
        console.print("3. Decompile APK")
        console.print("4. Back")
        
        choice = input("\nChoice: ")
        if choice == '1':
            os.system("adb devices")
        elif choice == '2':
            apk = input("APK path: ")
            os.system(f"adb install {apk}")
        elif choice == '3':
            apk = input("APK path: ")
            os.system(f"apktool d {apk}")
        input("\nPress Enter...")
    
    def web_toolkit(self):
        console.print("\n[bold cyan]🌐 WEB HACKING TOOLKIT[/]\n")
        console.print("1. Subdomain Enumeration")
        console.print("2. Directory Bruteforce")
        console.print("3. SQLMap")
        console.print("4. Back")
        
        choice = input("\nChoice: ")
        if choice == '1':
            domain = input("Domain: ")
            os.system(f"sublist3r -d {domain}")
        elif choice == '2':
            url = input("URL: ")
            os.system(f"gobuster dir -u {url} -w /usr/share/wordlists/dirb/common.txt")
        elif choice == '3':
            url = input("URL with param (e.g., http://target.com/page?id=1): ")
            os.system(f"sqlmap -u '{url}' --batch --dbs")
        input("\nPress Enter...")
    
    def password_toolkit(self):
        console.print("\n[bold cyan]🔐 PASSWORD CRACKING TOOLKIT[/]\n")
        console.print("1. Hashcat Wordlist")
        console.print("2. Hashcat Brute Force")
        console.print("3. John the Ripper")
        console.print("4. Back")
        
        choice = input("\nChoice: ")
        if choice == '1':
            hash_file = input("Hash file: ")
            os.system(f"hashcat -m 1000 -a 0 {hash_file} /usr/share/wordlists/rockyou.txt --show")
        elif choice == '2':
            hash_file = input("Hash file: ")
            console.print("[yellow]Example mask: ?d?d?d?d?d?d?d?d (8 digits)[/]")
            mask = input("Mask: ")
            os.system(f"hashcat -m 1000 -a 3 {hash_file} {mask}")
        elif choice == '3':
            hash_file = input("Hash file: ")
            os.system(f"john {hash_file}")
            os.system(f"john --show {hash_file}")
        input("\nPress Enter...")
    
    def show_menu(self):
        console.print(f"\n[bold cyan]{BRANDING['emoji']} MAIN MENU [/]\n")
        console.print(" 1. 🤖 AI Security Assistant")
        console.print(" 2. 📡 WiFi Hacking Toolkit")
        console.print(" 3. 📱 Mobile Testing Toolkit")
        console.print(" 4. 🌐 Web Hacking Toolkit")
        console.print(" 5. 🔐 Password Cracking Toolkit")
        console.print(" 6. ❌ Exit")
    
    def run(self):
        self.show_banner()
        
        console.print("\n[bold red]⚠️  AUTHORIZED USE ONLY ⚠️[/]")
        ans = input("Do you have permission? (yes/no): ")
        if ans.lower() not in ['yes', 'y']:
            console.print("[red]❌ Authorization required.[/]")
            return
        
        while True:
            self.show_menu()
            choice = input(f"\n{BRANDING['emoji']} Choice: ")
            
            if choice == '1':
                self.ai_chat()
            elif choice == '2':
                self.wifi_toolkit()
            elif choice == '3':
                self.mobile_toolkit()
            elif choice == '4':
                self.web_toolkit()
            elif choice == '5':
                self.password_toolkit()
            elif choice == '6':
                console.print(f"\n[red]{BRANDING['emoji']} Stay secure![/]")
                break
            else:
                console.print("[red]Invalid choice[/]")

if __name__ == "__main__":
    try:
        app = Project101()
        app.run()
    except KeyboardInterrupt:
        console.print(f"\n[yellow]{BRANDING['emoji']} Interrupted[/]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/]")
