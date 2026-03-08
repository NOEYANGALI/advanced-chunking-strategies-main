"""
Document Specific Splitting
Specialized splitters for Markdown, Python, JavaScript, and other languages.
No external API required.
"""

from rich import print
from rich.console import Console
from langchain_text_splitters import (
    MarkdownTextSplitter,
    PythonCodeTextSplitter,
    RecursiveCharacterTextSplitter,
    Language
)

console = Console()

def run_markdown():
    console.print("\n[bold yellow]Markdown Splitting:[/bold yellow]")
    splitter = MarkdownTextSplitter(chunk_size=40, chunk_overlap=0)
    markdown_text = """
# Fun in California

## Driving

Try driving on the 1 down to San Diego

### Food

Make sure to eat a burrito while you're there

## Hiking

Go to Yosemite
"""
    documents = splitter.create_documents([markdown_text])
    print(documents)
    return documents


def run_python():
    console.print("\n[bold yellow]Python Code Splitting:[/bold yellow]")
    python_text = """
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("John", 36)

for i in range(10):
    print (i)
"""
    python_splitter = PythonCodeTextSplitter(chunk_size=100, chunk_overlap=0)
    documents = python_splitter.create_documents([python_text])
    print(documents)
    return documents


def run_javascript():
    console.print("\n[bold yellow]JavaScript Code Splitting:[/bold yellow]")
    javascript_text = """
// Function is called, the return value will end up in x
let x = myFunction(4, 3);

function myFunction(a, b) {
// Function returns the product of a and b
  return a * b;
}
"""
    js_splitter = RecursiveCharacterTextSplitter.from_language(
        language=Language.JS, chunk_size=65, chunk_overlap=0
    )
    documents = js_splitter.create_documents([javascript_text])
    print(documents)
    return documents


def run():
    console.print("\n[bold cyan]#### Document Specific Splitting ####[/bold cyan]")
    
    markdown_docs = run_markdown()
    python_docs = run_python()
    js_docs = run_javascript()
    
    total = len(markdown_docs) + len(python_docs) + len(js_docs)
    console.print(f"\n[bold green]✓ Created {total} total chunks across all document types[/bold green]")
    
    return {
        'markdown': markdown_docs,
        'python': python_docs,
        'javascript': js_docs
    }


if __name__ == "__main__":
    run()
