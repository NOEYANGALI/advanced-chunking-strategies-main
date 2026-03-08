"""
Proposition-Based Chunking
Decomposes text into self-contained propositions using AI.
Requires: OpenAI API Key in .env file
"""

from dotenv import load_dotenv
load_dotenv()

from rich import print
from rich.console import Console
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from typing import List
from pydantic import BaseModel

console = Console()

class Sentences(BaseModel):
    sentences: List[str]


def run(filepath='content.txt', max_paragraphs=3):
    console.print("\n[bold cyan]#### Proposition-Based Chunking ####[/bold cyan]")
    console.print("[yellow]⚠ Requires OpenAI API - This may take some time and incur costs...[/yellow]\n")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        console.print(f"[bold red]Error: {filepath} not found![/bold red]")
        return []
    
    try:
        llm = ChatOpenAI(model='gpt-3.5-turbo')
        
        proposition_prompt = ChatPromptTemplate.from_template(
            """Decompose the following text into clear and simple propositions. 
            Each proposition should be a self-contained statement.
            
            Text: {input}
            
            Return the propositions as a list."""
        )
        
        llm_with_structure = llm.with_structured_output(Sentences)
        runnable = proposition_prompt | llm_with_structure
        
        def get_propositions(text):
            result = runnable.invoke({"input": text})
            return result.sentences
        
        paragraphs = text.split("\n\n")
        text_propositions = []
        
        for i, para in enumerate(paragraphs[:max_paragraphs]):
            console.print(f"[dim]Processing paragraph {i+1}/{min(len(paragraphs), max_paragraphs)}...[/dim]")
            propositions = get_propositions(para)
            text_propositions.extend(propositions)
            print(f"✓ Paragraph {i+1} completed")
        
        console.print(f"\n[bold green]✓ Created {len(text_propositions)} propositions[/bold green]")
        console.print("\n[bold]First 10 propositions:[/bold]")
        print(text_propositions[:10])
        
        return text_propositions
        
    except Exception as e:
        console.print(f"[bold red]Error: {str(e)}[/bold red]")
        console.print("[yellow]Make sure your OPENAI_API_KEY is set in .env file[/yellow]")
        return []


if __name__ == "__main__":
    run()
