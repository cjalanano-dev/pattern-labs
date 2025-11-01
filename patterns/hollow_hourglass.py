from rich.console import Console
from utils.helpers import clear_screen

console = Console()

def draw():
    clear_screen()
    n = int(input("Enter height (odd number recommended): "))
    console.print()

    # Upper half
    for i in range(n, 0, -1):
        spaces = " " * (n - i)
        if i == n or i == 1:
            line = "*" * (2 * i - 1)
        else:
            line = "*" + " " * (2 * i - 3) + "*"
        console.print(spaces + line, style="bold green")

    # Lower half
    for i in range(2, n + 1):
        spaces = " " * (n - i)
        if i == n or i == 1:
            line = "*" * (2 * i - 1)
        else:
            line = "*" + " " * (2 * i - 3) + "*"
        console.print(spaces + line, style="bold green")

    input("\nPress Enter to return to menu...")
