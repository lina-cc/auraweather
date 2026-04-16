import typer
from typing import List
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.align import Align

from src.services.geocoding import get_coordinates
from src.services.weather import get_current_weather, get_forecast
from src.core.exceptions import WeatherAppError

app = typer.Typer(help="CLI para obtener el clima usando Open-Meteo")
console = Console()

@app.callback()
def main():
    """Weather CLI App"""
    pass

@app.command()
def current(city: str = typer.Argument(..., help="Nombre de la ciudad (Ej: 'Buenos Aires', 'Madrid, ES')")):
    """Obtiene el clima actual de una ciudad."""
    try:
        with console.status(f"[bold cyan]Buscando '{city}'..."):
            location = get_coordinates(city)
            weather = get_current_weather(location.latitude, location.longitude)
            
        location_name = f"{location.name}"
        if location.country:
            location_name += f", {location.country}"
            
        # UI Setup using rich
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_row("[bold cyan]🌡️ Temp:", f"{weather.temperature}°C")
        table.add_row("[bold blue]💧 Humedad:", f"{weather.humidity}%")
        table.add_row("[bold green]💨 Viento:", f"{weather.windspeed} km/h")
        table.add_row("[bold blue]🌧️ Precip:", f"{weather.precipitation} mm")
        table.add_row("[bold yellow]☁️ Cielo:", f"{weather.condition}")

        panel = Panel(
            Align.center(table),
            title=f"⛅ Clima en {location_name}",
            border_style="cyan",
            expand=False
        )
        console.print("\n")
        console.print(Align.center(panel))
        console.print("\n")

    except WeatherAppError as e:
        console.print(f"[bold red]Error:[/] {str(e)}")
    except Exception as e:
        console.print(f"[bold red]Error inesperado:[/] {str(e)}")


@app.command()
def forecast(city: str = typer.Argument(..., help="Nombre de la ciudad")):
    """Obtiene el pronóstico a 5 días de una ciudad."""
    try:
        with console.status(f"[bold cyan]Obteniendo pronóstico para '{city}'..."):
            location = get_coordinates(city)
            forecast_data = get_forecast(location.latitude, location.longitude)
            
        location_name = f"{location.name}"
        if location.country:
            location_name += f", {location.country}"

        table = Table(title=f"📅 Pronóstico de 5 Días - {location_name}", border_style="blue", header_style="bold magenta")
        table.add_column("Fecha", justify="center")
        table.add_column("Condición", justify="center")
        table.add_column("Mínima", justify="right", style="cyan")
        table.add_column("Máxima", justify="right", style="red")
        table.add_column("Precipitación", justify="right", style="blue")

        for d in forecast_data.daily:
            table.add_row(
                d.date,
                d.condition,
                f"{d.min_temp}°C",
                f"{d.max_temp}°C",
                f"{d.precip_prob}%"
            )

        console.print("\n")
        console.print(Align.center(table))
        console.print("\n")

    except WeatherAppError as e:
        console.print(f"[bold red]Error:[/] {str(e)}")
    except Exception as e:
        console.print(f"[bold red]Error inesperado:[/] {str(e)}")


@app.command()
def compare(cities: List[str] = typer.Argument(..., help="Lista de ciudades a comparar separadas por un espacio")):
    """Compara el clima actual de múltiples ciudades."""
    if len(cities) < 2:
        console.print("[bold red]Ups! Necesitas proveer al menos 2 ciudades para comparar. Ejemplo: python -m src.main compare Madrid Paris[/]")
        raise typer.Exit(code=1)
        
    table = Table(title="🌐 Comparación de Clima", border_style="magenta", header_style="bold cyan")
    table.add_column("Ciudad", justify="left")
    table.add_column("Temp", justify="right", style="red")
    table.add_column("Cielo", justify="center", style="yellow")
    table.add_column("Humedad", justify="right", style="blue")
    table.add_column("Viento", justify="right", style="green")

    with console.status(f"[bold magenta]Procesando {len(cities)} ciudades..."):
        for city in cities:
            try:
                location = get_coordinates(city)
                weather = get_current_weather(location.latitude, location.longitude)
                
                table.add_row(
                    location.name,
                    f"{weather.temperature}°C",
                    weather.condition,
                    f"{weather.humidity}%",
                    f"{weather.windspeed} km/h"
                )
            except WeatherAppError as e:
                table.add_row(city, "[red]Error[/]", "[red]N/A[/]", "[red]N/A[/]", "[red]N/A[/]")
                
    console.print("\n")
    console.print(Align.center(table))
    console.print("\n")
