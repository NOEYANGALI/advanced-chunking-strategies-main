"""
Character Text Splitting
Basic chunking by splitting text into fixed character-size chunks.
No external API required.
"""

from rich import print
from rich.console import Console
from langchain_core.documents import Document
from langchain_text_splitters import CharacterTextSplitter

console = Console()

def run():
    console.print("\n[bold cyan]#### Character Text Splitting ####[/bold cyan]")
    
    text = "Text splitting in LangChain is a critical feature that facilitates the division of large texts into smaller, manageable segments. "
    
    # Manual Splitting
    console.print("\n[bold yellow]Manual Splitting:[/bold yellow]")
    chunks = []
    chunk_size = 35
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)
    
    documents = [Document(page_content=chunk, metadata={"source": "local"}) for chunk in chunks]
    print(documents)
    
    # Automatic Text Splitting
    console.print("\n[bold yellow]Automatic Splitting:[/bold yellow]")
    text_splitter = CharacterTextSplitter(chunk_size=35, chunk_overlap=0, separator='', strip_whitespace=False)
    documents = text_splitter.create_documents([text])
    print(documents)
    
    console.print(f"\n[bold green]✓ Created {len(documents)} chunks[/bold green]")
    return documents


if __name__ == "__main__":
    run()
