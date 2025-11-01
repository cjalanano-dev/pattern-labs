from rich.console import Console
from ui.menu import main_menu
from patterns import triangle, pyramid, diamond, hollow_hourglass
from utils.helpers import clear_screen

console = Console()

def run():
    while True:
        clear_screen()
        choice = main_menu()

        if choice == "1":
            triangle.draw()
        elif choice == "2":
            pyramid.draw()
        elif choice == "3":
            diamond.draw()
        elif choice == "4":
            hollow_hourglass.draw()
        elif choice.lower() in ["q", "quit", "exit"]:
            clear_screen()
            console.print("\n[bold red]Goodbye! Keep coding![/bold red] ")
            break
        else:
            console.print("[bold red]Invalid choice. Try again![/bold red]")
            input("Press Enter to continue...")

if __name__ == "__main__":
    run()
