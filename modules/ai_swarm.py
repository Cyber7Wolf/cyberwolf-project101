#!/usr/bin/env python3
"""
🐝 AI SWARM INTELLIGENCE - Multiple AI Agents Working Together
- Reconnaissance Agent
- Exploitation Agent
- Analysis Agent
- Learning Agent
"""

import threading
import queue
import time
import random
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel

console = Console()

class AIAgent:
    """Base AI Agent Class"""
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.tasks_completed = 0
        self.findings = []
        self.is_active = True
        
    def work(self, task_queue, result_queue):
        """Agent working method"""
        while self.is_active:
            try:
                task = task_queue.get(timeout=1)
                result = self.process_task(task)
                result_queue.put({
                    'agent': self.name,
                    'role': self.role,
                    'result': result,
                    'timestamp': datetime.now()
                })
                self.tasks_completed += 1
            except:
                pass
            time.sleep(0.1)
    
    def process_task(self, task):
        """Process assigned task - to be overridden"""
        pass

class ReconAgent(AIAgent):
    """Reconnaissance Agent - Discovers targets and services"""
    def __init__(self, name):
        super().__init__(name, 'Reconnaissance')
        
    def process_task(self, task):
        target = task.get('target')
        console.print(f"[cyan]🔍 {self.name} scanning {target}...[/]")
        time.sleep(random.uniform(0.5, 1.5))
        
        # Simulate findings
        findings = [
            {'type': 'port', 'value': 80, 'service': 'HTTP'},
            {'type': 'port', 'value': 443, 'service': 'HTTPS'},
            {'type': 'port', 'value': 22, 'service': 'SSH'},
            {'type': 'technology', 'value': 'nginx/1.18.0'},
            {'type': 'technology', 'value': 'PHP/7.4'}
        ]
        
        return {
            'target': target,
            'findings': random.sample(findings, 3),
            'agent': self.name
        }

class ExploitAgent(AIAgent):
    """Exploitation Agent - Attempts exploits on discovered services"""
    def __init__(self, name):
        super().__init__(name, 'Exploitation')
        
    def process_task(self, task):
        target = task.get('target')
        service = task.get('service')
        console.print(f"[red]💀 {self.name} exploiting {service} on {target}...[/]")
        time.sleep(random.uniform(1, 2))
        
        # Simulate exploit success based on service
        success_rates = {
            'HTTP': 0.3,
            'HTTPS': 0.2,
            'SSH': 0.4
        }
        
        success = random.random() < success_rates.get(service, 0.25)
        
        return {
            'target': target,
            'service': service,
            'success': success,
            'agent': self.name,
            'payload': 'reverse_tcp' if success else None
        }

class AnalysisAgent(AIAgent):
    """Analysis Agent - Correlates findings and suggests attacks"""
    def __init__(self, name):
        super().__init__(name, 'Analysis')
        
    def process_task(self, task):
        findings = task.get('findings', [])
        console.print(f"[yellow]🧠 {self.name} analyzing {len(findings)} findings...[/]")
        time.sleep(random.uniform(0.5, 1))
        
        # Analyze and prioritize
        recommendations = []
        for finding in findings:
            if finding.get('service') == 'HTTP':
                recommendations.append('Test for SQL injection and XSS')
            elif finding.get('service') == 'SSH':
                recommendations.append('Attempt credential brute force')
        
        return {
            'recommendations': recommendations,
            'priority': 'HIGH' if recommendations else 'LOW',
            'agent': self.name
        }

class LearningAgent(AIAgent):
    """Learning Agent - Updates AI knowledge base from results"""
    def __init__(self, name):
        super().__init__(name, 'Learning')
        self.knowledge = {}
        
    def process_task(self, task):
        results = task.get('results', [])
        console.print(f"[green]🧠 {self.name} learning from {len(results)} results...[/]")
        time.sleep(random.uniform(0.3, 0.8))
        
        # Update knowledge
        for result in results:
            if result.get('success'):
                key = f"{result.get('service')}_exploit"
                self.knowledge[key] = self.knowledge.get(key, 0) + 1
        
        return {
            'knowledge_updated': len(results),
            'total_knowledge': len(self.knowledge),
            'agent': self.name
        }

class AISwarm:
    """Multi-Agent AI Swarm Coordinator"""
    def __init__(self):
        self.agents = []
        self.task_queue = queue.Queue()
        self.result_queue = queue.Queue()
        self.results = []
        self.active = False
        
    def add_agent(self, agent):
        """Add an agent to the swarm"""
        self.agents.append(agent)
        
    def start_swarm(self):
        """Start all agents"""
        self.active = True
        self.threads = []
        
        for agent in self.agents:
            thread = threading.Thread(target=agent.work, args=(self.task_queue, self.result_queue))
            thread.start()
            self.threads.append(thread)
            
        console.print(f"[green]✅ AI Swarm started with {len(self.agents)} agents[/]")
        
    def stop_swarm(self):
        """Stop all agents"""
        self.active = False
        for agent in self.agents:
            agent.is_active = False
        
        for thread in self.threads:
            thread.join(timeout=2)
            
        console.print("[yellow]🛑 AI Swarm stopped[/]")
        
    def assign_task(self, task):
        """Assign task to swarm"""
        self.task_queue.put(task)
        
    def collect_results(self, timeout=5):
        """Collect results from agents"""
        results = []
        start = time.time()
        
        while time.time() - start < timeout:
            try:
                result = self.result_queue.get(timeout=0.5)
                results.append(result)
                self.results.append(result)
            except:
                pass
                
        return results
    
    def run_pentest(self, target):
        """Run complete pentest with swarm intelligence"""
        console.print(f"\n[bold red]🐝 AI SWARM PENTEST ON {target}[/]\n")
        
        # Phase 1: Reconnaissance
        console.print("[bold cyan]Phase 1: Swarm Reconnaissance[/]")
        recon_agents = [a for a in self.agents if a.role == 'Reconnaissance']
        
        for agent in recon_agents:
            self.assign_task({'target': target, 'type': 'recon'})
        
        recon_results = self.collect_results(3)
        
        # Collect findings
        all_findings = []
        for result in recon_results:
            all_findings.extend(result.get('result', {}).get('findings', []))
        
        # Phase 2: Analysis
        console.print("\n[bold cyan]Phase 2: Swarm Analysis[/]")
        analysis_agents = [a for a in self.agents if a.role == 'Analysis']
        
        for agent in analysis_agents:
            self.assign_task({'findings': all_findings, 'type': 'analysis'})
        
        analysis_results = self.collect_results(3)
        
        # Phase 3: Exploitation
        console.print("\n[bold red]Phase 3: Swarm Exploitation[/]")
        exploit_agents = [a for a in self.agents if a.role == 'Exploitation']
        
        # Get unique services from findings
        services = set()
        for finding in all_findings:
            if finding.get('service'):
                services.add(finding.get('service'))
        
        for service in services:
            for agent in exploit_agents:
                self.assign_task({'target': target, 'service': service, 'type': 'exploit'})
        
        exploit_results = self.collect_results(5)
        
        # Phase 4: Learning
        console.print("\n[bold green]Phase 4: Swarm Learning[/]")
        learning_agents = [a for a in self.agents if a.role == 'Learning']
        
        for agent in learning_agents:
            self.assign_task({'results': exploit_results, 'type': 'learn'})
        
        learning_results = self.collect_results(3)
        
        # Display summary
        self.display_summary(recon_results, exploit_results, analysis_results)
        
        return {
            'recon': recon_results,
            'exploits': exploit_results,
            'analysis': analysis_results,
            'learning': learning_results
        }
    
    def display_summary(self, recon, exploits, analysis):
        """Display swarm results summary"""
        console.print("\n[bold green]══════════════════════════════════════════════════════════════════[/]")
        console.print("[bold green]                    🐝 AI SWARM SUMMARY[/]")
        console.print("[bold green]══════════════════════════════════════════════════════════════════[/]")
        
        # Recon table
        recon_table = Table(title="Reconnaissance Findings")
        recon_table.add_column("Agent", style="cyan")
        recon_table.add_column("Target", style="yellow")
        recon_table.add_column("Findings", style="green")
        
        for r in recon:
            findings = r.get('result', {}).get('findings', [])
            recon_table.add_row(
                r.get('agent', 'Unknown'),
                r.get('result', {}).get('target', 'N/A'),
                str(len(findings))
            )
        console.print(recon_table)
        
        # Exploit table
        exploit_table = Table(title="Exploitation Results")
        exploit_table.add_column("Agent", style="cyan")
        exploit_table.add_column("Service", style="yellow")
        exploit_table.add_column("Success", style="green")
        
        for e in exploits:
            result = e.get('result', {})
            exploit_table.add_row(
                e.get('agent', 'Unknown'),
                result.get('service', 'N/A'),
                "✅" if result.get('success') else "❌"
            )
        console.print(exploit_table)
        
        # Statistics
        total_exploits = len(exploits)
        successful = len([e for e in exploits if e.get('result', {}).get('success')])
        
        console.print(f"\n[bold]Statistics:[/]")
        console.print(f"  • Total Agents: {len(self.agents)}")
        console.print(f"  • Exploits Attempted: {total_exploits}")
        console.print(f"  • Successful Exploits: {successful}")
        console.print(f"  • Success Rate: {successful/max(1,total_exploits)*100:.1f}%")
        console.print(f"  • Tasks Completed: {sum(a.tasks_completed for a in self.agents)}")

def create_swarm():
    """Create and configure AI swarm"""
    swarm = AISwarm()
    
    # Add 2 Recon Agents
    swarm.add_agent(ReconAgent("Recon-Wolf-1"))
    swarm.add_agent(ReconAgent("Recon-Wolf-2"))
    
    # Add 2 Exploit Agents
    swarm.add_agent(ExploitAgent("Exploit-Wolf-1"))
    swarm.add_agent(ExploitAgent("Exploit-Wolf-2"))
    
    # Add 1 Analysis Agent
    swarm.add_agent(AnalysisAgent("Analysis-Wolf"))
    
    # Add 1 Learning Agent
    swarm.add_agent(LearningAgent("Learning-Wolf"))
    
    return swarm

def demo_swarm():
    """Demo the AI swarm"""
    console.print("[bold cyan]🐝 Creating AI Swarm...[/]")
    swarm = create_swarm()
    
    console.print("[bold green]✅ Swarm created with 6 agents[/]\n")
    
    swarm.start_swarm()
    
    target = input("Enter target for swarm pentest: ")
    
    results = swarm.run_pentest(target)
    
    swarm.stop_swarm()
    
    return results

if __name__ == "__main__":
    demo_swarm()
