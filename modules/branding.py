#!/usr/bin/env python3
"""
🐺 CYBERWOLF BRANDING - Professional branding for all tools
"""

from rich.console import Console
from rich.panel import Panel

console = Console()

CYBERWOLF_BRANDING = {
    'name': 'CyberWolf',
    'emoji': '🐺',
    'colors': {
        'primary': '#00ff88',
        'secondary': '#1a1a2e',
        'accent': '#ff4444'
    },
    'tagline': 'The Wolf Watches. The Wolf Protects.',
    'version': '3.0.0'
}

def show_branding():
    """Display CyberWolf branding"""
    branding = f"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                         🐺 CYBERWOLF SECURITY 🐺                           ║
║                    ${CYBERWOLF_BRANDING['tagline']}                    ║
║                              v{CYBERWOLF_BRANDING['version']}                              ║
╚═══════════════════════════════════════════════════════════════════════════╝
    """
    console.print(branding, style="bold green")

def create_branded_panel(title, content, border_style="green"):
    """Create a branded panel"""
    return Panel(
        content,
        title=f"🐺 {title}",
        border_style=border_style,
        subtitle=CYBERWOLF_BRANDING['tagline']
    )

def add_emoji(text, emoji="🐺"):
    """Add emoji to text"""
    return f"{emoji} {text}"

if __name__ == "__main__":
    show_branding()
