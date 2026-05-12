#!/usr/bin/env python3
"""
📄 CYBERWOLF AI - Automatic PDF Report Generator
Professional pentest reports with one click
"""

import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from rich.console import Console
from rich.panel import Panel

console = Console()

class PDFReporter:
    def __init__(self, target, findings, exploits, ai_stats):
        self.target = target
        self.findings = findings
        self.exploits = exploits
        self.ai_stats = ai_stats
        self.timestamp = datetime.now()
        
    def generate(self):
        """Generate professional PDF report"""
        
        filename = f"reports/CyberWolf_Report_{self.target}_{self.timestamp.strftime('%Y%m%d_%H%M%S')}.pdf"
        os.makedirs('reports', exist_ok=True)
        
        doc = SimpleDocTemplate(filename, pagesize=A4,
                               rightMargin=72, leftMargin=72,
                               topMargin=72, bottomMargin=72)
        
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#00ff88'),
            spaceAfter=30,
            alignment=1
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#00ff88'),
            spaceAfter=12,
            spaceBefore=12
        )
        
        story = []
        
        # Title
        story.append(Paragraph(f"🐺 CyberWolf AI Pentest Report", title_style))
        story.append(Spacer(1, 12))
        story.append(Paragraph(f"<b>Target:</b> {self.target}", styles['Normal']))
        story.append(Paragraph(f"<b>Date:</b> {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
        story.append(Paragraph(f"<b>Report ID:</b> CW-{self.timestamp.strftime('%Y%m%d')}-{abs(hash(self.target)) % 10000}", styles['Normal']))
        story.append(Spacer(1, 30))
        
        # Executive Summary
        story.append(Paragraph("Executive Summary", heading_style))
        story.append(Paragraph(f"This report summarizes the findings from an autonomous AI penetration test conducted on {self.target}. "
                              f"The assessment identified {len(self.findings)} potential vulnerabilities with {len([f for f in self.findings if f.get('severity') == 'CRITICAL'])} critical severity issues.",
                              styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Statistics Table
        story.append(Paragraph("Assessment Statistics", heading_style))
        
        stats_data = [
            ['Metric', 'Value'],
            ['Total Vulnerabilities', str(len(self.findings))],
            ['Critical Severity', str(len([f for f in self.findings if f.get('severity') == 'CRITICAL']))],
            ['High Severity', str(len([f for f in self.findings if f.get('severity') == 'HIGH']))],
            ['Medium Severity', str(len([f for f in self.findings if f.get('severity') == 'MEDIUM']))],
            ['Low Severity', str(len([f for f in self.findings if f.get('severity') == 'LOW']))],
            ['AI Learning Rate', f"{self.ai_stats.get('learning_rate', 0.8) * 100:.0f}%"],
            ['Total Exploits Attempted', str(len(self.exploits))]
        ]
        
        stats_table = Table(stats_data, colWidths=[200, 100])
        stats_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a1a2e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#00ff88')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))
        story.append(stats_table)
        story.append(Spacer(1, 20))
        
        # Vulnerabilities Section
        story.append(Paragraph("Detailed Findings", heading_style))
        
        for i, finding in enumerate(self.findings, 1):
            severity_color = "#ff4444" if finding.get('severity') == 'CRITICAL' else "#ff8800" if finding.get('severity') == 'HIGH' else "#ffaa00"
            story.append(Paragraph(f"<b>{i}. {finding.get('name', 'Unknown')}</b>", styles['Normal']))
            story.append(Paragraph(f"<b>Severity:</b> <font color='{severity_color}'>{finding.get('severity', 'UNKNOWN')}</font>", styles['Normal']))
            story.append(Paragraph(f"<b>Port:</b> {finding.get('port', 'N/A')}", styles['Normal']))
            story.append(Paragraph(f"<b>Description:</b> {finding.get('description', 'No description available')}", styles['Normal']))
            story.append(Paragraph(f"<b>Remediation:</b> {finding.get('remediation', 'Apply security patches and updates')}", styles['Normal']))
            story.append(Spacer(1, 10))
        
        story.append(PageBreak())
        
        # Exploits Section
        story.append(Paragraph("Exploit Attempts", heading_style))
        
        for i, exploit in enumerate(self.exploits, 1):
            story.append(Paragraph(f"<b>{i}. {exploit.get('name', 'Unknown')}</b>", styles['Normal']))
            story.append(Paragraph(f"<b>Status:</b> {'✅ Successful' if exploit.get('success') else '❌ Failed'}", styles['Normal']))
            story.append(Paragraph(f"<b>CVE:</b> {exploit.get('cve', 'N/A')}", styles['Normal']))
            story.append(Spacer(1, 10))
        
        story.append(PageBreak())
        
        # AI Learning Section
        story.append(Paragraph("AI Learning Statistics", heading_style))
        
        ai_data = [
            ['Metric', 'Value'],
            ['Total Attacks Learned', str(self.ai_stats.get('total_attacks', 0))],
            ['Successful Exploits', str(self.ai_stats.get('successful', 0))],
            ['Success Rate', f"{self.ai_stats.get('success_rate', 0) * 100:.1f}%"],
            ['Knowledge Base Size', str(self.ai_stats.get('knowledge_size', 0))],
            ['AI Version', '4.0.0']
        ]
        
        ai_table = Table(ai_data, colWidths=[200, 100])
        ai_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a1a2e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#00ff88')),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))
        story.append(ai_table)
        story.append(Spacer(1, 30))
        
        # Recommendations
        story.append(Paragraph("Recommendations", heading_style))
        recommendations = [
            "1. Patch all critical and high-severity vulnerabilities immediately",
            "2. Implement proper input validation and output encoding",
            "3. Enable security headers (X-Frame-Options, CSP, HSTS)",
            "4. Regular security awareness training for employees",
            "5. Implement network segmentation and least privilege access",
            "6. Deploy Web Application Firewall (WAF)",
            "7. Enable comprehensive logging and monitoring",
            "8. Conduct regular vulnerability scans and penetration tests"
        ]
        
        for rec in recommendations:
            story.append(Paragraph(rec, styles['Normal']))
            story.append(Spacer(1, 5))
        
        story.append(Spacer(1, 30))
        
        # Footer
        story.append(Paragraph("<i>Report generated by CyberWolf AI Autonomous Pentester</i>", styles['Normal']))
        story.append(Paragraph("<i>For authorized security testing only</i>", styles['Normal']))
        
        # Build PDF
        doc.build(story)
        
        console.print(f"[green]✅ PDF Report generated: {filename}[/]")
        return filename

# Quick test function
def generate_sample_report():
    sample_findings = [
        {'name': 'Missing Security Headers', 'severity': 'MEDIUM', 'port': 80, 
         'description': 'HTTP security headers are missing', 'remediation': 'Add security headers'},
        {'name': 'Open SMB Port', 'severity': 'HIGH', 'port': 445,
         'description': 'SMB port exposed to network', 'remediation': 'Block port 445'}
    ]
    sample_exploits = [
        {'name': 'EternalBlue (MS17-010)', 'success': True, 'cve': 'CVE-2017-0144'},
        {'name': 'SMB Brute Force', 'success': False, 'cve': 'N/A'}
    ]
    sample_stats = {'learning_rate': 0.85, 'total_attacks': 25, 'successful': 18, 'success_rate': 0.72}
    
    reporter = PDFReporter('example.com', sample_findings, sample_exploits, sample_stats)
    return reporter.generate()

if __name__ == "__main__":
    generate_sample_report()
