#!/usr/bin/env python3
"""
🌐 AI INTERNET LEARNER - Automatically learns from:
- CVE Databases (NVD, CVE.org)
- Exploit-DB
- GitHub repositories
- Security blogs (PortSwigger, TheHackerNews)
- Pastebin intelligence
"""

import requests
import json
import re
import time
from datetime import datetime
from bs4 import BeautifulSoup
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

class InternetLearner:
    def __init__(self):
        self.knowledge_base = self.load_knowledge()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def load_knowledge(self):
        try:
            with open('training/knowledge_base.json', 'r') as f:
                return json.load(f)
        except:
            return {'vulnerabilities': [], 'exploits': [], 'learned_at': []}
    
    def save_knowledge(self):
        with open('training/knowledge_base.json', 'w') as f:
            json.dump(self.knowledge_base, f, indent=2)
    
    def fetch_cve_feed(self):
        """Fetch latest CVEs from NVD"""
        console.print("\n[bold cyan]📊 Fetching latest CVEs from NVD...[/]")
        
        try:
            # NVD API (free, public)
            url = "https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=20"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                cves = []
                
                for vuln in data.get('vulnerabilities', []):
                    cve = vuln['cve']
                    cves.append({
                        'id': cve['id'],
                        'description': cve['descriptions'][0]['value'][:200],
                        'severity': cve.get('metrics', {}).get('cvssMetricV31', [{}])[0].get('cvssData', {}).get('baseSeverity', 'UNKNOWN'),
                        'score': cve.get('metrics', {}).get('cvssMetricV31', [{}])[0].get('cvssData', {}).get('baseScore', 0),
                        'source': 'NVD'
                    })
                    
                    # Log new CVE
                    console.print(f"  [red]⚠️ New CVE: {cve['id']} [{cve.get('metrics', {}).get('cvssMetricV31', [{}])[0].get('cvssData', {}).get('baseSeverity', 'UNKNOWN')}][/]")
                
                return cves
        except Exception as e:
            console.print(f"[red]Error fetching CVEs: {e}[/]")
        
        return []
    
    def fetch_exploit_db(self):
        """Fetch recent exploits from Exploit-DB"""
        console.print("\n[bold cyan]💀 Fetching latest exploits from Exploit-DB...[/]")
        
        try:
            url = "https://www.exploit-db.com/exploits?format=json"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                exploits = []
                
                for exploit in data[:10]:
                    exploits.append({
                        'title': exploit.get('title', 'Unknown'),
                        'type': exploit.get('type', 'Unknown'),
                        'platform': exploit.get('platform', 'Unknown'),
                        'date': exploit.get('date', 'Unknown'),
                        'source': 'Exploit-DB'
                    })
                    console.print(f"  [yellow]💣 New exploit: {exploit.get('title', 'Unknown')[:50]}[/]")
                
                return exploits
        except:
            pass
        
        return []
    
    def fetch_github_vulnerabilities(self):
        """Fetch security-related GitHub repos and tools"""
        console.print("\n[bold cyan]🐙 Fetching GitHub security tools...[/]")
        
        try:
            url = "https://api.github.com/search/repositories?q=security+exploit+vulnerability&sort=updated&per_page=10"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                tools = []
                
                for repo in data.get('items', []):
                    tools.append({
                        'name': repo['name'],
                        'description': repo['description'][:100] if repo['description'] else '',
                        'stars': repo['stargazers_count'],
                        'url': repo['html_url'],
                        'source': 'GitHub'
                    })
                    console.print(f"  [green]🐙 New tool: {repo['name']} ({repo['stargazers_count']} ⭐)[/]")
                
                return tools
        except:
            pass
        
        return []
    
    def fetch_security_blogs(self):
        """Parse security blogs for new techniques"""
        console.print("\n[bold cyan]📰 Scanning security blogs...[/]")
        
        blogs = [
            ('The Hacker News', 'https://thehackernews.com/'),
            ('PortSwigger Research', 'https://portswigger.net/research'),
            ('Google Security Blog', 'https://security.googleblog.com/'),
        ]
        
        techniques = []
        
        for name, url in blogs:
            try:
                response = self.session.get(url, timeout=10)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    titles = soup.find_all(['h1', 'h2', 'h3'])
                    
                    for title in titles[:3]:
                        text = title.get_text()[:100]
                        if any(word in text.lower() for word in ['vulnerability', 'exploit', 'attack', 'bypass', '0day']):
                            techniques.append({
                                'title': text,
                                'source': name,
                                'url': url
                            })
                            console.print(f"  [cyan]📰 New technique: {text[:50]}...[/]")
            except:
                pass
        
        return techniques
    
    def learn_from_internet(self):
        """Main learning function"""
        console.print("\n[bold green]🧠 AI LEARNING FROM INTERNET...[/]")
        console.print("[dim]This may take a few moments[/]\n")
        
        all_cves = self.fetch_cve_feed()
        all_exploits = self.fetch_exploit_db()
        all_tools = self.fetch_github_vulnerabilities()
        all_techniques = self.fetch_security_blogs()
        
        # Update knowledge base
        if not self.knowledge_base.get('vulnerabilities'):
            self.knowledge_base['vulnerabilities'] = []
        if not self.knowledge_base.get('exploits'):
            self.knowledge_base['exploits'] = []
        if not self.knowledge_base.get('tools'):
            self.knowledge_base['tools'] = []
        
        # Add new items
        for cve in all_cves:
            if cve['id'] not in [v['id'] for v in self.knowledge_base['vulnerabilities']]:
                self.knowledge_base['vulnerabilities'].append(cve)
        
        for exploit in all_exploits:
            if exploit['title'] not in [e['title'] for e in self.knowledge_base['exploits']]:
                self.knowledge_base['exploits'].append(exploit)
        
        for tool in all_tools:
            if tool['name'] not in [t['name'] for t in self.knowledge_base['tools']]:
                self.knowledge_base['tools'].append(tool)
        
        self.knowledge_base['last_updated'] = datetime.now().isoformat()
        self.save_knowledge()
        
        # Summary
        console.print("\n[bold green]══════════════════════════════════════════════════════════════════[/]")
        console.print("[bold green]                    🌐 AI LEARNING COMPLETE![/]")
        console.print("[bold green]══════════════════════════════════════════════════════════════════[/]")
        console.print(f"\n  📊 Learned {len(all_cves)} new CVEs")
        console.print(f"  💣 Learned {len(all_exploits)} new exploits")
        console.print(f"  🐙 Learned {len(all_tools)} new GitHub tools")
        console.print(f"  📰 Learned {len(all_techniques)} new techniques")
        console.print(f"\n[green]✅ Knowledge base updated with {len(self.knowledge_base['vulnerabilities'])} total vulnerabilities[/]")
        
        return self.knowledge_base
    
    def display_knowledge(self):
        """Display current knowledge base"""
        console.print("\n[bold cyan]📚 AI KNOWLEDGE BASE[/]\n")
        
        # CVE Table
        if self.knowledge_base.get('vulnerabilities'):
            table = Table(title="🔥 Recent Vulnerabilities", border_style="red")
            table.add_column("CVE ID", style="cyan")
            table.add_column("Severity", style="bold")
            table.add_column("Description", style="white")
            
            for cve in self.knowledge_base['vulnerabilities'][:10]:
                severity_color = "red" if cve.get('severity') == "HIGH" else "yellow" if cve.get('severity') == "MEDIUM" else "green"
                table.add_row(
                    cve.get('id', 'Unknown'),
                    f"[{severity_color}]{cve.get('severity', 'Unknown')}[/]",
                    cve.get('description', '')[:50]
                )
            console.print(table)
        
        # Tools Table
        if self.knowledge_base.get('tools'):
            tools_table = Table(title="🛠️ Security Tools Found", border_style="green")
            tools_table.add_column("Tool Name", style="cyan")
            tools_table.add_column("Stars", style="yellow")
            tools_table.add_column("Description", style="white")
            
            for tool in self.knowledge_base['tools'][:10]:
                tools_table.add_row(
                    tool.get('name', 'Unknown'),
                    str(tool.get('stars', 0)),
                    tool.get('description', '')[:40]
                )
            console.print(tools_table)

if __name__ == "__main__":
    learner = InternetLearner()
    learner.learn_from_internet()
    learner.display_knowledge()
