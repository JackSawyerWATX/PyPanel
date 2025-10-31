from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

console = Console()
table = Table(title="Sober Society")
table.add_column("Name", style="cyan", no_wrap=True)
table.add_column("Role", style="magenta")
table.add_column("Age", style="green")
table.add_row("Matthew", "Council", "40")
table.add_row("Drew", "Engineer", "35")
table.add_row("Gage", "Collaborator", "38")
table.add_row("Clayton", "Designer", "27")
table.add_row("Jonathan", "Developer", "35")
console.print(Panel("[bold cyan] Sober Society[/bold cyan]"))
console.print(Panel(table, border_style="yellow"))
