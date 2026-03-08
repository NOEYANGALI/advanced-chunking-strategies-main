"""
Agentic Chunking
AI agent intelligently organizes propositions into coherent chunks.
Requires: OpenAI API Key in .env file
"""

from dotenv import load_dotenv
load_dotenv()

from rich import print
from rich.console import Console
from agentic_chunker import AgenticChunker
import chunking_5_proposition

console = Console()

def run(text_propositions=None, filepath='content.txt'):
    console.print("\n[bold cyan]#### Agentic Chunking ####[/bold cyan]")
    console.print("[yellow]⚠ Requires OpenAI API - This may take some time and incur costs...[/yellow]\n")
    
    # If no propositions provided, generate them first
    if text_propositions is None:
        console.print("[dim]No propositions provided. Running Proposition-Based Chunking first...[/dim]\n")
        text_propositions = chunking_5_proposition.run(filepath)
        
        if not text_propositions:
            console.print("[bold red]Failed to generate propositions. Exiting.[/bold red]")
            return []
    
    try:
        ac = AgenticChunker()
        ac.add_propositions(text_propositions)
        
        console.print("\n[bold yellow]Chunk Summary:[/bold yellow]")
        ac.pretty_print_chunks()
        
        chunks = ac.get_chunks(get_type='list_of_strings')
        console.print(f"\n[bold green]✓ Created {len(chunks)} agentic chunks[/bold green]")
        
        console.print("\n[bold]Chunks as strings:[/bold]")
        print(chunks)
        
        return chunks
        
    except Exception as e:
        console.print(f"[bold red]Error: {str(e)}[/bold red]")
        console.print("[yellow]Make sure your OPENAI_API_KEY is set in .env file[/yellow]")
        return []


if __name__ == "__main__":
    run()
