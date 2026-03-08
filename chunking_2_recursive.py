"""
Recursive Character Text Splitting
Splits text recursively by trying different separators (paragraphs, sentences, etc.).
No external API required.
"""

from rich import print
from rich.console import Console
from langchain_text_splitters import RecursiveCharacterTextSplitter

console = Console()

def run(filepath='content.txt'):
    console.print("\n[bold cyan]#### Recursive Character Text Splitting ####[/bold cyan]")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        console.print(f"[bold red]Error: {filepath} not found![/bold red]")
        return []
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=65, 
        chunk_overlap=0, 
        separators=["\n"]
    )
    documents = text_splitter.create_documents([text])
    
    print(documents)
    console.print(f"\n[bold green]✓ Created {len(documents)} chunks[/bold green]")
    
    return documents


if __name__ == "__main__":
    run()
