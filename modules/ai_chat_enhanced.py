"""
🤖 Enhanced AI Chat Assistant - Cybersecurity Expert
"""

import random
import re

class CyberWolfAI:
    def __init__(self):
        self.knowledge = {
            # SQL Injection
            'sql': {
                'patterns': ['sql', 'injection', 'database', 'query'],
                'response': """SQL Injection is a code injection technique that attacks data-driven applications.
                
🔍 Detection: Test with: ' OR '1'='1
💀 Exploitation: Use sqlmap: sqlmap -u "http://target.com/page?id=1"
🛡️ Prevention: Use parameterized queries, input validation, WAF"""
            },
            
            # XSS
            'xss': {
                'patterns': ['xss', 'cross-site', 'script', 'javascript', 'alert'],
                'response': """Cross-Site Scripting (XSS) injects malicious scripts into web pages.
                
🔍 Types: Reflected, Stored, DOM-based
💀 Test: <script>alert('XSS')</script>
🛡️ Prevention: Output encoding, CSP headers, input sanitization"""
            },
            
            # CSRF
            'csrf': {
                'patterns': ['csrf', 'cross-site request', 'xsrf'],
                'response': """CSRF tricks users into executing unwanted actions.
                
💀 Test: Create malicious HTML forms
🛡️ Prevention: Anti-CSRF tokens, SameSite cookies, Referer validation"""
            },
            
            # Command Injection
            'cmd': {
                'patterns': ['command', 'rce', 'remote code', 'shell'],
                'response': """Command Injection executes arbitrary OS commands.
                
🔍 Test: ; ls, | whoami, && dir
💀 Example: ; cat /etc/passwd
🛡️ Prevention: Input validation, avoid system() calls"""
            },
            
            # Buffer Overflow
            'buffer': {
                'patterns': ['buffer', 'overflow', 'stack', 'heap', 'bof'],
                'response': """Buffer Overflow overwrites memory to control execution.
                
🔧 Tools: GDB, Immunity Debugger, pattern_create
💀 Exploit: Overwrite EIP/RIP with shellcode address
🛡️ Prevention: ASLR, DEP, Stack Canaries"""
            },
            
            # Metasploit
            'msf': {
                'patterns': ['metasploit', 'msf', 'msfconsole', 'exploit', 'payload'],
                'response': """Metasploit Framework for exploitation.
                
📋 Commands:
  msfconsole -q
  search [exploit name]
  use exploit/...
  set RHOSTS target
  run"""
            },
            
            # Nmap
            'nmap': {
                'patterns': ['nmap', 'port scan', 'network scan'],
                'response': """Nmap for network discovery.
                
🔥 Common scans:
  nmap -sV target.com
  nmap -p- target.com
  nmap -sS -sC target.com"""
            },
            
            # Burp Suite
            'burp': {
                'patterns': ['burp', 'proxy', 'intruder', 'repeater'],
                'response': """Burp Suite for web testing.
                
🔧 Features:
  Proxy - Intercept traffic
  Intruder - Automate attacks
  Repeater - Manual testing
  Scanner - Vulnerability detection"""
            },
            
            # Hash cracking
            'hash': {
                'patterns': ['hash', 'crack', 'password', 'john', 'hashcat'],
                'response': """Password hash cracking.
                
🔧 Tools:
  John the Ripper: john hash.txt
  Hashcat: hashcat -m 0 hash.txt wordlist.txt
  Rainbow tables: Ophcrack"""
            },
            
            # Privilege Escalation
            'privesc': {
                'patterns': ['privesc', 'privilege', 'escalation', 'root', 'admin'],
                'response': """Privilege Escalation techniques.
                
🐧 Linux:
  sudo -l, SUID binaries, kernel exploits
  LinEnum, LinPeas
  
🪟 Windows:
  AlwaysInstallElevated, Unquoted paths
  PowerUp, WinPeas"""
            },
            
            # Phishing
            'phish': {
                'patterns': ['phish', 'social', 'email', 'fake'],
                'response': """Phishing awareness and testing.
                
⚠️ Red Flags:
  Urgent language, spelling errors
  Suspicious links, fake sender
  Request for credentials
🛡️ Protection: 2FA, Security training"""
            },
            
            # API Security
            'api': {
                'patterns': ['api', 'rest', 'graphql', 'endpoint'],
                'response': """API Security Testing.
                
🔍 Check:
  Authentication/Authorization
  Rate limiting, Input validation
  Excessive data exposure
🔧 Tools: Postman, Burp Suite, Kiterunner"""
            },
            
            # Cloud Security
            'cloud': {
                'patterns': ['cloud', 'aws', 'azure', 'gcp', 's3'],
                'response': """Cloud Security Assessment.
                
☁️ AWS:
  S3 bucket permissions
  IAM misconfigurations
  EC2 security groups
🔧 Tools: ScoutSuite, Prowler, CloudMapper"""
            },
            
            # Default
            'default': {
                'patterns': [],
                'response': """I'm CyberWolf AI - Your cybersecurity expert!

I can help with:
🔹 Web vulnerabilities (SQLi, XSS, CSRF, SSRF)
🔹 Network attacks (Nmap, Metasploit)
🔹 Password cracking (Hashcat, John)
🔹 Privilege escalation (Linux/Windows)
🔹 API & Cloud security
🔹 Phishing & Social engineering

Ask me something specific! 🐺"""
            }
        }
    
    def respond(self, question):
        """Generate AI response"""
        question_lower = question.lower()
        
        # Check each topic
        for topic, data in self.knowledge.items():
            if any(pattern in question_lower for pattern in data['patterns']):
                return data['response']
        
        # Return default response
        return self.knowledge['default']['response']
    
    def chat(self):
        """Interactive chat session"""
        console = Console()
        console.print("\n[bold green]🤖 CyberWolf AI Assistant Ready![/]\n")
        console.print("[dim]Ask me about vulnerabilities, attacks, tools, or defenses[/]\n")
        
        while True:
            user_input = input("You: ")
            if user_input.lower() in ['exit', 'quit', 'bye']:
                console.print("[yellow]🤖 AI: Stay secure! Goodbye![/]")
                break
            
            response = self.respond(user_input)
            console.print(f"[green]🤖 AI: {response}[/]\n")

if __name__ == "__main__":
    from rich.console import Console
    ai = CyberWolfAI()
    ai.chat()
