import os
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def banner():
    os.system('clear')
    console.print("[bold magenta]NEXUS-SENTINEL V2.0[/bold magenta]", justify="center")
    console.print("[dim white]Created by Quantum Nexus Labs[/dim white]", justify="center")
    console.print("-" * 50, style="blue")

def start_services(platform):
    # Lance le serveur en arrière-plan
    subprocess.Popen(["python", "server.py"], stdout=subprocess.DEVNULL)
    # Lance Cloudflared pour le lien international
    console.print(f"[bold yellow][*] Génération du lien international pour {platform}...[/bold yellow]")
    os.system("cloudflared tunnel --url http://127.0.0.1:8080")

def menu():
    banner()
    table = Table(title="SELECT TARGET PLATFORM", border_style="cyan")
    table.add_column("ID", style="magenta")
    table.add_column("PLATFORM", style="white")

    platforms = ["Instagram", "Facebook", "TikTok", "Google", "Snapchat", "Netflix", "Spotify", "GitHub", "Twitter", "Discord"]
    
    for i, p in enumerate(platforms, 1):
        table.add_row(str(i), p)
    
    console.print(table)
    choice = input("\n[SYSTEM_READY] > ")
    
    if choice.isdigit() and 1 <= int(choice) <= 10:
        target = platforms[int(choice)-1]
        start_services(target)

if __name__ == "__main__":
    menu()

