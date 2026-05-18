import typer
from rich.console import Console
from rich.prompt import Prompt
import questionary
from core.generator import get_available_themes, get_coordinates, create_poster, generate_output_filename

app = typer.Typer(help="MapToCanvas CLI - Generate minimalist map posters.")
console = Console()

def show_banner():
    console.print()
    console.print("[bold blue]Project:[/bold blue] MapToCanvas")
    console.print("[bold blue]Author:[/bold blue]  vipulx")
    console.print("[bold blue]GitHub:[/bold blue]  vipulx/maptocanvas")
    console.print("-" * 40)
    console.print()

@app.command("interactive", help="Run the interactive poster generator wizard.")
def interactive():
    show_banner()
    console.print("[bold cyan]Welcome to MapToCanvas![/bold cyan]")
    city = questionary.text("What city do you want to map?").ask()
    if not city:
        return
    country = questionary.text(f"Which country is {city} in?").ask()
    if not country:
        return
        
    themes = get_available_themes()
    theme = questionary.select(
        "Choose a theme:",
        choices=themes,
        default="terracotta"
    ).ask()
    
    if not theme:
        return

    dist_str = questionary.text("Enter map distance radius in meters (default 18000):", default="18000").ask()
    if not dist_str:
        return
    try:
        dist = int(dist_str)
    except ValueError:
        dist = 18000

    generate_map(city, country, theme, dist)

@app.command("generate", help="Generate a map poster using flags.")
def generate(
    city: str = typer.Option(..., "--city", "-c", help="City name"),
    country: str = typer.Option(..., "--country", "-C", help="Country name"),
    theme: str = typer.Option("terracotta", "--theme", "-t", help="Theme name"),
    dist: int = typer.Option(18000, "--distance", "-d", help="Map radius in meters")
):
    show_banner()
    generate_map(city, country, theme, dist)

def generate_map(city: str, country: str, theme: str, dist: int):
    console.print(f"\n[bold green]Generating map for {city}, {country} (Radius: {dist}m) with {theme} theme...[/bold green]")
    try:
        point = get_coordinates(city, country)
        output_file = generate_output_filename(city, theme, "png")
        
        console.print("[dim]Fetching data and rendering (this may take a moment)...[/dim]")
        create_poster(
            city=city,
            country=country,
            point=point,
            dist=dist,
            output_file=output_file,
            output_format="png",
            theme_name=theme
        )
        console.print(f"[bold cyan]Success![/bold cyan] Poster saved to {output_file}")
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    if ctx.invoked_subcommand is None:
        interactive()

if __name__ == "__main__":
    app()
