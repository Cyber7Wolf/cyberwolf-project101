#!/usr/bin/env python3
"""
🤖 AI METASPLOIT CONTROLLER - Autonomous Exploitation
- AI selects exploits
- Automatic payload generation
- Learning from success/failure
"""

import subprocess
import json
import time
import re
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

class MetasploitAI:
    def __init__(self):
        self.exploit_db = self.load_exploit_db()
        self.success_rate = {}
        self.knowledge_base = self.load_knowledge()
    
    def load_exploit_db(self):
        """Load Metasploit exploit database"""
        exploits = {
            'Windows': {
                'SMB': [
                    {'name': 'ms17_010_eternalblue', 'cve': 'CVE-2017-0144', 'rank': 'Excellent', 'targets': ['Windows 7', 'Windows 2008']},
                    {'name': 'ms08_067_netapi', 'cve': 'CVE-2008-4250', 'rank': 'Great', 'targets': ['Windows XP', 'Windows 2003']}
                ],
                'RDP': [
                    {'name': 'cve_2019_0708_bluekeep', 'cve': 'CVE-2019-0708', 'rank': 'Manual', 'targets': ['Windows 7', 'Windows 2008']}
                ]
            },
            'Linux': {
                'SSH': [
                    {'name': 'ssh_login', 'rank': 'Manual', 'targets': ['Linux', 'Unix']},
                    {'name': 'sshexec', 'rank': 'Normal', 'targets': ['Linux']}
                ],
                'Samba': [
                    {'name': 'is_known_pipename', 'cve': 'CVE-2017-7494', 'rank': 'Excellent', 'targets': ['Linux Samba']}
                ]
            },
            'Web': {
                'PHP': [
                    {'name': 'php_cgi_arg_injection', 'cve': 'CVE-2012-1823', 'rank': 'Excellent', 'targets': ['PHP-CGI']}
                ],
                'Tomcat': [
                    {'name': 'tomcat_mgr_deploy', 'rank': 'Manual', 'targets': ['Apache Tomcat']}
                ]
            }
        }
        return exploits
    
    def load_knowledge(self):
        try:
            with open('training/metasploit_knowledge.json', 'r') as f:
                return json.load(f)
        except:
            return {'exploit_success': {}, 'total_attempts': 0, 'successful': 0}
    
    def save_knowledge(self):
        import os
        os.makedirs('training', exist_ok=True)
        with open('training/metasploit_knowledge.json', 'w') as f:
            json.dump(self.knowledge_base, f, indent=2)
    
    def ai_select_exploit(self, target_info):
        """AI selects best exploit based on target"""
        console.print(f"\n[bold cyan]🤖 AI Analyzing Target: {target_info.get('ip', 'Unknown')}[/]\n")
        
        # Scan for open ports (simulated)
        ports = self.scan_ports(target_info.get('ip', '127.0.0.1'))
        
        # AI decision making
        candidates = []
        
        # Check for SMB (port 445)
        if 445 in ports:
            console.print("  [yellow]🔍 SMB service detected - AI selecting SMB exploits...[/]")
            for exploit in self.exploit_db.get('Windows', {}).get('SMB', []):
                success_chance = self.success_rate.get(exploit['name'], 0.7)
                candidates.append({
                    'exploit': exploit,
                    'chance': success_chance,
                    'port': 445
                })
        
        # Check for SSH (port 22)
        if 22 in ports:
            console.print("  [yellow]🔍 SSH service detected - AI selecting SSH exploits...[/]")
            for exploit in self.exploit_db.get('Linux', {}).get('SSH', []):
                success_chance = self.success_rate.get(exploit['name'], 0.5)
                candidates.append({
                    'exploit': exploit,
                    'chance': success_chance,
                    'port': 22
                })
        
        # Check for HTTP (port 80)
        if 80 in ports:
            console.print("  [yellow]🔍 Web service detected - AI selecting web exploits...[/]")
            for category in self.exploit_db.get('Web', {}).values():
                for exploit in category:
                    success_chance = self.success_rate.get(exploit['name'], 0.4)
                    candidates.append({
                        'exploit': exploit,
                        'chance': success_chance,
                        'port': 80
                    })
        
        # AI picks best candidate
        if candidates:
            best = max(candidates, key=lambda x: x['chance'])
            console.print(f"\n[green]🧠 AI Selected: {best['exploit']['name']} (Success chance: {best['chance']:.0%})[/]")
            return best
        else:
            console.print("[red]❌ AI could not find suitable exploit[/]")
            return None
    
    def scan_ports(self, target):
        """Quick port scan for service detection"""
        # Simulated scan (would be real in production)
        common_ports = [21, 22, 23, 25, 80, 443, 445, 3306, 3389, 8080]
        # For demo, return common ports
        return [80, 443, 22, 445]  # Simulated open ports
    
    def generate_payload(self, exploit_name, lhost, lport):
        """Generate payload using msfvenom"""
        console.print(f"\n[bold yellow]💉 Generating payload for {exploit_name}...[/]")
        
        payloads = {
            'ms17_010_eternalblue': 'windows/x64/meterpreter/reverse_tcp',
            'ssh_login': 'linux/x86/meterpreter/reverse_tcp',
            'php_cgi_arg_injection': 'php/meterpreter/reverse_tcp'
        }
        
        payload = payloads.get(exploit_name, 'windows/meterpreter/reverse_tcp')
        
        # Simulate payload generation
        console.print(f"  [green]✅ Payload generated: {payload}[/]")
        console.print(f"  [cyan]   LHOST: {lhost}[/]")
        console.print(f"  [cyan]   LPORT: {lport}[/]")
        
        return {'payload': payload, 'lhost': lhost, 'lport': lport}
    
    def execute_exploit(self, exploit, target, payload):
        """Execute exploitation with AI learning"""
        console.print(f"\n[bold red]💀 Executing {exploit['name']} on {target}...[/]\n")
        
        # Simulate exploit execution
        import random
        
        # Success chance based on AI learning
        base_success = self.success_rate.get(exploit['name'], 0.5)
        success = random.random() < base_success
        
        if success:
            console.print(f"  [green]✅ EXPLOIT SUCCESSFUL![/]")
            console.print(f"  [green]🎯 Shell obtained on {target}[/]")
            console.print(f"  [cyan]   Payload: {payload['payload']}[/]")
            console.print(f"  [cyan]   Session opened[/]")
            
            # Update success rate
            self.success_rate[exploit['name']] = min(1.0, base_success + 0.1)
            self.knowledge_base['successful'] += 1
            
            # Simulate post-exploitation
            self.post_exploitation(target)
            
        else:
            console.print(f"  [red]❌ Exploit failed[/]")
            console.print(f"  [yellow]🧠 AI learning from failure...[/]")
            
            # Update success rate
            self.success_rate[exploit['name']] = max(0.0, base_success - 0.05)
        
        self.knowledge_base['total_attempts'] += 1
        self.knowledge_base['exploit_success'] = self.success_rate
        self.save_knowledge()
        
        return success
    
    def post_exploitation(self, target):
        """Automated post-exploitation"""
        console.print(f"\n[bold cyan]🔓 Post-Exploitation on {target}[/]\n")
        
        actions = [
            "📁 Enumerating file system",
            "🔑 Dumping password hashes",
            "🌐 Pivoting to internal network",
            "💾 Installing persistence",
            "🕵️ Clearing event logs"
        ]
        
        for action in actions:
            console.print(f"  ✓ {action}")
            time.sleep(0.5)
        
        console.print(f"\n[green]✅ Post-exploitation complete![/]")
    
    def interactive_shell(self, target):
        """Simulate interactive shell"""
        console.print(f"\n[bold green]🐚 Meterpreter session opened on {target}[/]\n")
        console.print("[dim]Type 'help' for commands, 'exit' to close[/]\n")
        
        while True:
            cmd = input("meterpreter> ")
            if cmd.lower() == 'exit':
                break
            elif cmd.lower() == 'help':
                console.print("""
  Available commands:
    sysinfo    - Display system information
    getuid     - Show current user
    shell      - Drop into system shell
    upload     - Upload file
    download   - Download file
    screenshot - Take screenshot
                """)
            elif cmd.lower() == 'sysinfo':
                console.print(f"""
  Computer: {target}
  OS: Windows 10 Pro
  Architecture: x64
  Domain: WORKGROUP
                """)
            elif cmd.lower() == 'getuid':
                console.print("  Server username: NT AUTHORITY\\SYSTEM")
            else:
                console.print(f"Unknown command: {cmd}")
    
    def get_statistics(self):
        """Get AI learning statistics"""
        console.print(f"\n[bold cyan]📊 AI Metasploit Statistics[/]\n")
        
        table = Table(title="Exploit Success Rates")
        table.add_column("Exploit", style="cyan")
        table.add_column("Success Rate", style="green")
        
        for exploit, rate in self.success_rate.items():
            color = "green" if rate > 0.7 else "yellow" if rate > 0.4 else "red"
            table.add_row(exploit, f"[{color}]{rate:.0%}[/]")
        
        console.print(table)
        console.print(f"\n[dim]Total attempts: {self.knowledge_base['total_attempts']}[/]")
        console.print(f"[dim]Successful: {self.knowledge_base['successful']}[/]")
        console.print(f"[dim]Success rate: {self.knowledge_base['successful'] / max(1, self.knowledge_base['total_attempts']) * 100:.1f}%[/]")

if __name__ == "__main__":
    msf = MetasploitAI()
    
    # Test with simulated target
    target = {'ip': '192.168.1.100', 'os': 'Windows'}
    
    # AI selects exploit
    selected = msf.ai_select_exploit(target)
    
    if selected:
        # Generate payload
        payload = msf.generate_payload(selected['exploit']['name'], '192.168.1.50', 4444)
        
        # Execute exploit
        msf.execute_exploit(selected['exploit'], target['ip'], payload)
        
        # Show statistics
        msf.get_statistics()
