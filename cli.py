"""CLI viewer for the Come Follow Me 2027 Sunday School schedule."""

import sys
from datetime import date
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.columns import Columns

from generate_cards import SCHEDULE

console = Console()

MONTHS = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def find_current_week():
    today = date.today()
    best = 0
    for i, (sunday, _, _) in enumerate(SCHEDULE):
        if sunday <= today:
            best = i
    return best


def make_card(index):
    sunday, scripture, title = SCHEDULE[index]
    week_num = index + 1
    date_str = sunday.strftime("%B %-d, %Y")

    header = Text(date_str, style="bright_white")
    header.append(f"  •  Week {week_num}", style="dim white")

    body = Text(title, style="bold bright_cyan")
    body.append(f"\n{scripture}", style="bright_yellow")

    return Panel(
        Text.assemble(body),
        title=header,
        width=60,
        border_style="gold1",
    )


def show_week(index):
    console.print(make_card(index))


def show_all():
    cards = [make_card(i) for i in range(len(SCHEDULE))]
    # Print in rows of 2
    for i in range(0, len(cards), 2):
        console.print(Columns(cards[i:i+2], equal=True))


def main():
    args = sys.argv[1:]

    if not args:
        # Show current week
        idx = find_current_week()
        show_week(idx)
        return

    if args[0] == "all":
        show_all()
        return

    if args[0] == "next":
        idx = min(find_current_week() + 1, len(SCHEDULE) - 1)
        show_week(idx)
        return

    # Try week number
    try:
        week = int(args[0])
        if 1 <= week <= len(SCHEDULE):
            show_week(week - 1)
        else:
            console.print(f"[red]Week must be 1–{len(SCHEDULE)}[/red]")
    except ValueError:
        console.print("[red]Usage: cli.py [all | next | <week number>][/red]")


if __name__ == "__main__":
    main()
