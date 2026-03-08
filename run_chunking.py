#!/usr/bin/env python3
"""
Main runner script for all chunking strategies.
Usage: 
    python run_chunking.py              # Interactive menu
    python run_chunking.py 1            # Run strategy 1
    python run_chunking.py 1 2 3        # Run strategies 1, 2, and 3
    python run_chunking.py all          # Run all strategies
    python run_chunking.py free         # Run free strategies (1-3)
    python run_chunking.py openai       # Run OpenAI strategies (4-6)
"""

import sys
from rich import print
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm

# Import all chunking strategies
import chunking_1_character
import chunking_2_recursive
import chunking_3_document_specific
import chunking_4_semantic
import chunking_5_proposition
import chunking_6_agentic

console = Console()

STRATEGIES = {
    '1': {
        'name': 'Character Text Splitting',
        'module': chunking_1_character,
        'openai': False
    },
    '2': {
        'name': 'Recursive Character Text Splitting',
        'module': chunking_2_recursive,
        'openai': False
    },
    '3': {
        'name': 'Document Specific Splitting',
        'module': chunking_3_document_specific,
        'openai': False
    },
    '4': {
        'name': 'Semantic Chunking',
        'module': chunking_4_semantic,
        'openai': True
    },
    '5': {
        'name': 'Proposition-Based Chunking',
        'module': chunking_5_proposition,
        'openai': True
    },
    '6': {
        'name': 'Agentic Chunking',
        'module': chunking_6_agentic,
        'openai': True
    }
}


def show_menu():
    """Display the main menu"""
    table = Table(title="Advanced Chunking Strategies", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Chunking Strategy", style="green", width=40)
    table.add_column("OpenAI Required", style="yellow", width=15)
    table.add_column("File to Run", style="blue")
    
    for key, info in STRATEGIES.items():
        api_required = "Yes ⚠" if info['openai'] else "No"
        filename = f"chunking_{key}_{info['name'].split()[0].lower()}.py"
        table.add_row(key, info['name'], api_required, filename)
    
    table.add_row("", "", "", "")
    table.add_row("all", "Run All Strategies (1-6)", "Yes (4-6)", "run_chunking.py all")
    table.add_row("free", "Run Free Strategies (1-3)", "No", "run_chunking.py free")
    table.add_row("openai", "Run OpenAI Strategies (4-6)", "Yes", "run_chunking.py openai")
    table.add_row("0", "Exit", "-", "-")
    
    console.print(table)


def run_strategy(strategy_num):
    """Run a specific chunking strategy"""
    if strategy_num not in STRATEGIES:
        console.print(f"[bold red]Invalid strategy: {strategy_num}[/bold red]")
        return
    
    info = STRATEGIES[strategy_num]
    console.print(f"\n[bold blue]Running: {info['name']}[/bold blue]")
    
    try:
        info['module'].run()
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Strategy interrupted by user[/bold yellow]")
    except Exception as e:
        console.print(f"[bold red]Error running strategy: {str(e)}[/bold red]")


def run_multiple(strategy_nums):
    """Run multiple strategies"""
    for i, num in enumerate(strategy_nums, 1):
        console.print(f"\n{'='*70}")
        console.print(f"[bold cyan]Strategy {i}/{len(strategy_nums)}[/bold cyan]")
        console.print('='*70)
        run_strategy(num)
        
        if i < len(strategy_nums):
            console.print("\n")


def run_all():
    """Run all strategies"""
    run_multiple(['1', '2', '3', '4', '5', '6'])


def run_free():
    """Run only free (non-OpenAI) strategies"""
    console.print("\n[bold green]Running Free Strategies (No API costs)[/bold green]")
    run_multiple(['1', '2', '3'])


def run_openai():
    """Run only OpenAI strategies"""
    console.print("\n[bold yellow]Running OpenAI Strategies (API costs apply)[/bold yellow]")
    run_multiple(['4', '5', '6'])


def interactive_mode():
    """Run in interactive menu mode"""
    console.print("\n[bold blue]Welcome to Advanced Chunking Strategies![/bold blue]")
    console.print("[dim]You can run individual strategies or combinations as needed.[/dim]\n")
    
    while True:
        show_menu()
        
        console.print("\n[bold]Enter your choice:[/bold]")
        console.print("[dim]- Single strategy: 1[/dim]")
        console.print("[dim]- Multiple strategies: 1,2,3[/dim]")
        console.print("[dim]- Presets: all, free, openai[/dim]")
        console.print("[dim]- Exit: 0[/dim]\n")
        
        choice = Prompt.ask("Choice").strip().lower()
        
        if choice == '0' or choice == 'exit' or choice == 'quit':
            console.print("\n[bold green]Thank you for using Advanced Chunking Strategies![/bold green]")
            break
        elif choice == 'all':
            run_all()
        elif choice == 'free':
            run_free()
        elif choice == 'openai':
            run_openai()
        elif ',' in choice:
            # Multiple strategies
            strategy_nums = [s.strip() for s in choice.split(',')]
            valid_nums = [n for n in strategy_nums if n in STRATEGIES]
            if valid_nums:
                run_multiple(valid_nums)
            else:
                console.print("[bold red]No valid strategies selected[/bold red]")
        elif choice in STRATEGIES:
            run_strategy(choice)
        else:
            console.print(f"[bold red]Invalid choice: {choice}[/bold red]")
        
        # Ask to continue
        if choice != '0':
            console.print("\n" + "="*70 + "\n")
            if not Confirm.ask("[bold]Continue with another strategy?[/bold]", default=True):
                console.print("\n[bold green]Thank you for using Advanced Chunking Strategies![/bold green]")
                break


def main():
    """Main entry point"""
    args = sys.argv[1:]
    
    if not args:
        # No arguments - run interactive mode
        interactive_mode()
    elif len(args) == 1:
        arg = args[0].lower()
        if arg == 'all':
            run_all()
        elif arg == 'free':
            run_free()
        elif arg == 'openai':
            run_openai()
        elif arg in STRATEGIES:
            run_strategy(arg)
        elif arg in ['help', '-h', '--help']:
            console.print(__doc__)
        else:
            console.print(f"[bold red]Invalid argument: {arg}[/bold red]")
            console.print("\nRun without arguments for interactive menu, or see help:")
            console.print("[cyan]python run_chunking.py --help[/cyan]")
    else:
        # Multiple arguments - run multiple strategies
        valid_nums = [n for n in args if n in STRATEGIES]
        if valid_nums:
            run_multiple(valid_nums)
        else:
            console.print("[bold red]No valid strategies provided[/bold red]")
            console.print("Valid options: 1, 2, 3, 4, 5, 6, all, free, openai")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[bold yellow]Program interrupted by user[/bold yellow]")
        sys.exit(0)
