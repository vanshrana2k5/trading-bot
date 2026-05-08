import os
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from dotenv import load_dotenv

from bot import setup_logging, BinanceClient, place_order

load_dotenv()
console = Console()


def main(
    symbol:     str            = typer.Option(..., "--symbol",     "-s",  help="e.g. BTCUSDT"),
    side:       str            = typer.Option(..., "--side",       "-d",  help="BUY or SELL"),
    order_type: str            = typer.Option(..., "--type",       "-t",  help="MARKET, LIMIT, STOP_MARKET"),
    quantity:   float          = typer.Option(..., "--quantity",   "-q",  help="Order quantity"),
    price:      Optional[float]= typer.Option(None,"--price",      "-p",  help="Required for LIMIT"),
    stop_price: Optional[float]= typer.Option(None,"--stop-price",        help="Required for STOP_MARKET"),
):
    """Binance Futures Testnet Trading Bot"""
    setup_logging()

    api_key    = os.getenv("BINANCE_API_KEY", "").strip()
    api_secret = os.getenv("BINANCE_API_SECRET", "").strip()

    if not api_key or not api_secret:
        console.print("[bold red]ERROR:[/] Set BINANCE_API_KEY and BINANCE_API_SECRET in .env file.")
        raise typer.Exit(code=1)

    client = BinanceClient(api_key=api_key, api_secret=api_secret)

    # Print request summary
    summary = Table(show_header=False, box=None, padding=(0, 2))
    summary.add_row("Symbol",   f"[bold cyan]{symbol.upper()}[/]")
    summary.add_row("Side",     f"[bold green]{side.upper()}[/]" if side.upper() == "BUY" else f"[bold red]{side.upper()}[/]")
    summary.add_row("Type",     order_type.upper())
    summary.add_row("Quantity", str(quantity))
    if price:
        summary.add_row("Price", str(price))
    if stop_price:
        summary.add_row("Stop Price", str(stop_price))

    console.print(Panel(summary, title="[bold]Order Request[/]", border_style="yellow"))

    try:
        response = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )
    except ValueError as e:
        console.print(f"\n[bold red]Validation Error:[/] {e}")
        raise typer.Exit(code=1)
    except RuntimeError as e:
        console.print(f"\n[bold red]API Error:[/] {e}")
        raise typer.Exit(code=1)

    # Print response
    result = Table(show_header=False, box=None, padding=(0, 2))
    result.add_row("Order ID",     str(response.get("orderId",      "N/A")))
    result.add_row("Status",       str(response.get("status",       "N/A")))
    result.add_row("Executed Qty", str(response.get("executedQty",  "N/A")))
    result.add_row("Avg Price",    str(response.get("avgPrice",     "N/A")))
    result.add_row("Client OID",   str(response.get("clientOrderId","N/A")))

    console.print(Panel(result, title="[bold]Order Response[/]", border_style="green"))
    console.print("\n[bold green]✓ Order placed successfully![/]\n")


if __name__ == "__main__":
    typer.run(main)