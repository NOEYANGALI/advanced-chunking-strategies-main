from dotenv import load_dotenv
load_dotenv()

from rich import print
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from langchain_core.documents import Document
from langchain_community.chat_models import ChatOllama
from langchain_community.vectorstores import Chroma
from langchain_community import embeddings
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

console = Console()
local_llm = ChatOllama(model="mistral")

# RAG
def rag(chunks, collection_name):
    from langchain_community.embeddings import OllamaEmbeddings
    vectorstore = Chroma.from_documents(
        documents=chunks,
        collection_name=collection_name,
        embedding=OllamaEmbeddings(model='nomic-embed-text'),
    )
    retriever = vectorstore.as_retriever()

    prompt_template = """Answer the question based only on the following context:
    {context}
    Question: {question}
    """
    prompt = ChatPromptTemplate.from_template(prompt_template)

    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | local_llm
        | StrOutputParser()
    )
    result = chain.invoke("What is the use of Text Splitting?")
    print(result)


def character_text_splitting():
    """1. Character Text Splitting"""
    print("\n#### Character Text Splitting ####")

    text = "Text splitting in LangChain is a critical feature that facilitates the division of large texts into smaller, manageable segments. "

    # Manual Splitting
    chunks = []
    chunk_size = 35 # Characters
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)
    documents = [Document(page_content=chunk, metadata={"source": "local"}) for chunk in chunks]
    print(documents)

    # Automatic Text Splitting
    from langchain_text_splitters import CharacterTextSplitter
    text_splitter = CharacterTextSplitter(chunk_size = 35, chunk_overlap=0, separator='', strip_whitespace=False)
    documents = text_splitter.create_documents([text])
    print(documents)


def recursive_character_text_splitting():
    """2. Recursive Character Text Splitting"""
    print("\n#### Recursive Character Text Splitting ####")

    from langchain_text_splitters import RecursiveCharacterTextSplitter
    with open('content.txt', 'r', encoding='utf-8') as file:
        text = file.read()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size = 65, chunk_overlap=0, separators=["\n"]) # ["\n\n", "\n", " ", ""] 65,450
    print(text_splitter.create_documents([text])) 


def document_specific_splitting():
    """3. Document Specific Splitting"""
    print("\n#### Document Specific Splitting ####")

    # Document Specific Splitting - Markdown
    from langchain_text_splitters import MarkdownTextSplitter
    splitter = MarkdownTextSplitter(chunk_size = 40, chunk_overlap=0)
    markdown_text = """
# Fun in California

## Driving

Try driving on the 1 down to San Diego

### Food

Make sure to eat a burrito while you're there

## Hiking

Go to Yosemite
"""
    print(splitter.create_documents([markdown_text]))

    # Document Specific Splitting - Python
    from langchain_text_splitters import PythonCodeTextSplitter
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
    print(python_splitter.create_documents([python_text]))

    # Document Specific Splitting - Javascript
    from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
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
    print(js_splitter.create_documents([javascript_text]))


def semantic_chunking():
    """4. Semantic Chunking"""
    print("\n#### Semantic Chunking ####")

    from langchain_experimental.text_splitter import SemanticChunker
    from langchain_openai.embeddings import OpenAIEmbeddings

    with open('content.txt', 'r', encoding='utf-8') as file:
        text = file.read()

    # Percentile - all differences between sentences are calculated, and then any difference greater than the X percentile is split
    text_splitter = SemanticChunker(OpenAIEmbeddings())
    text_splitter = SemanticChunker(
        OpenAIEmbeddings(), breakpoint_threshold_type="percentile" # "standard_deviation", "interquartile"
    )
    documents = text_splitter.create_documents([text])
    print(documents)


def proposition_based_chunking():
    """5. Proposition-Based Chunking"""
    print("\n#### Proposition-Based Chunking ####")

    # https://arxiv.org/pdf/2312.06648.pdf

    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from typing import List
    from pydantic import BaseModel

    with open('content.txt', 'r', encoding='utf-8') as file:
        text = file.read()

    llm = ChatOpenAI(model='gpt-3.5-turbo')

    # Define the prompt for extracting propositions
    proposition_prompt = ChatPromptTemplate.from_template(
        """Decompose the following text into clear and simple propositions. 
        Each proposition should be a self-contained statement.
        
        Text: {input}
        
        Return the propositions as a list."""
    )

    class Sentences(BaseModel):
        sentences: List[str]
        
    # Extraction using structured output
    llm_with_structure = llm.with_structured_output(Sentences)
    runnable = proposition_prompt | llm_with_structure
        
    # Extraction
    def get_propositions(text):
        result = runnable.invoke({"input": text})
        return result.sentences
        
    paragraphs = text.split("\n\n")
    text_propositions = []
    for i, para in enumerate(paragraphs[:5]):
        propositions = get_propositions(para)
        text_propositions.extend(propositions)
        print (f"Done with {i}")

    print (f"You have {len(text_propositions)} propositions")
    print(text_propositions[:10])


def agentic_chunking():
    """6. Agentic Chunking"""
    print("\n#### Agentic Chunking ####")

    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from typing import List
    from pydantic import BaseModel

    with open('content.txt', 'r', encoding='utf-8') as file:
        text = file.read()

    llm = ChatOpenAI(model='gpt-3.5-turbo')

    # Define the prompt for extracting propositions
    proposition_prompt = ChatPromptTemplate.from_template(
        """Decompose the following text into clear and simple propositions. 
        Each proposition should be a self-contained statement.
        
        Text: {input}
        
        Return the propositions as a list."""
    )

    class Sentences(BaseModel):
        sentences: List[str]
        
    # Extraction using structured output
    llm_with_structure = llm.with_structured_output(Sentences)
    runnable = proposition_prompt | llm_with_structure
        
    # Extraction
    def get_propositions(text):
        result = runnable.invoke({"input": text})
        return result.sentences
        
    paragraphs = text.split("\n\n")
    text_propositions = []
    for i, para in enumerate(paragraphs[:5]):
        propositions = get_propositions(para)
        text_propositions.extend(propositions)
        print (f"Done with {i}")

    print (f"You have {len(text_propositions)} propositions")
    print(text_propositions[:10])

    from agentic_chunker import AgenticChunker
    ac = AgenticChunker()
    ac.add_propositions(text_propositions)
    print(ac.pretty_print_chunks())
    chunks = ac.get_chunks(get_type='list_of_strings')
    print(chunks)
    documents = [Document(page_content=chunk, metadata={"source": "local"}) for chunk in chunks]

    # RAG section - Requires Ollama to be running locally
    # Uncomment the line below if you have Ollama installed and running
    # rag(documents, "agentic-chunks")


if __name__ == "__main__":
    # Run all chunking strategies
    character_text_splitting()
    recursive_character_text_splitting()
    document_specific_splitting()
    semantic_chunking()
    proposition_based_chunking()
    agentic_chunking()
