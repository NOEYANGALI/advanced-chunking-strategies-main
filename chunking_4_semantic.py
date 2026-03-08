"""
Semantic Chunking
Uses embeddings to split text based on semantic meaning rather than fixed sizes.
Requires: OpenAI API Key in .env file
"""

from dotenv import load_dotenv
load_dotenv()

from rich import print
from rich.console import Console
from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai.embeddings import OpenAIEmbeddings

console = Console()

def run(filepath='content.txt'):
    console.print("\n[bold cyan]#### Semantic Chunking ####[/bold cyan]")
    console.print("[yellow]⚠ Requires OpenAI API - This may take some time and incur costs...[/yellow]\n")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        console.print(f"[bold red]Error: {filepath} not found![/bold red]")
        return []
    
    try:
        text_splitter = SemanticChunker(
            OpenAIEmbeddings(),
            breakpoint_threshold_type="standard_deviation"  # Options: "standard_deviation", "interquartile"
        )
        documents = text_splitter.create_documents([text])
        
        print(documents)
        console.print(f"\n[bold green]✓ Created {len(documents)} semantic chunks[/bold green]")
        
        return documents
        
    except Exception as e:
        console.print(f"[bold red]Error: {str(e)}[/bold red]")
        console.print("[yellow]Make sure your OPENAI_API_KEY is set in .env file[/yellow]")
        return []


if __name__ == "__main__":
    run()
