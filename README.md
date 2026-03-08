# Advanced Chunking Strategies

> 6 text chunking strategies for RAG systems—from basic splits to AI agents. Modular, cost-effective, production-ready.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-latest-green.svg)](https://python.langchain.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ⚡ Quick Start

```bash
git clone https://github.com/aliiqbal208/advanced-chunking-strategies
cd advanced-chunking-strategies
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your OpenAI API key
python run_chunking.py
```

## 📊 Strategies at a Glance

| # | Strategy | API | Best For |
|---|----------|-----|----------|
| 1 | Character | ❌ | Prototyping |
| 2 | Recursive | ❌ | **General use (recommended)** |
| 3 | Document-Specific | ❌ | Code/Markdown |
| 4 | Semantic | ✅ | Topic coherence |
| 5 | Proposition | ✅ | Fact extraction |
| 6 | Agentic | ✅ | Intelligent organization |

## 🚀 Usage

### Interactive Menu (Recommended)

The `run_chunking.py` script provides multiple ways to run strategies:

#### Interactive Menu Mode (Default)
```bash
python run_chunking.py
```
- Shows a menu with all options
- Select individual strategies or combinations
- User-friendly interface with Rich formatting

#### Command-Line Arguments
```bash
python run_chunking.py 1        # Single strategy
python run_chunking.py 1 2 3    # Multiple strategies
python run_chunking.py free     # Free strategies only (1-3)
python run_chunking.py openai   # OpenAI strategies (4-6)
python run_chunking.py all      # All strategies
```

### Direct Execution
```bash
python chunking_2_recursive.py  # Run strategy directly
```

### Python Module
```python
import chunking_2_recursive
docs = chunking_2_recursive.run('my_file.txt')
```

## 🎯 When to Use Each Strategy

| Your Need | Recommended Strategy |
|-----------|---------------------|
| General text processing | **Recursive Character** (Strategy 2) |
| Code/Technical docs | **Document-Specific** (Strategy 3) |
| Research/Analysis | **Semantic** (Strategy 4) |
| Fact extraction | **Proposition-Based** (Strategy 5) |
| Intelligent organization | **Agentic** (Strategy 6) |
| Quick prototype | **Character** (Strategy 1) |

## 🛠️ Strategy Overview

### 1. Character Splitting
Simple fixed-size chunks. Fast but breaks mid-sentence.

### 2. Recursive Splitting ⭐ 
Intelligently respects paragraphs → sentences → words. **Best for most use cases.**

### 3. Document-Specific
Specialized for code (Python, JS) and Markdown. Preserves structure.

### 4. Semantic (OpenAI)
Groups by meaning using embeddings. Topic-aware chunking.

### 5. Proposition (OpenAI)
Extracts atomic facts. Perfect for knowledge graphs.

### 6. Agentic (OpenAI)
AI agent auto-organizes content with titles and summaries.

### Python API
```python
import chunking_2_recursive
docs = chunking_2_recursive.run('my_file.txt')
```

---

## 🔧 Setup

**Requirements:** Python 3.8+, OpenAI API key (for strategies 4-6)

```bash
git clone https://github.com/aliiqbal208/advanced-chunking-strategies
cd advanced-chunking-strategies
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your OPENAI_API_KEY
python run_chunking.py
```

**Security:** Never commit `.env` files. Monitor usage at [OpenAI Dashboard](https://platform.openai.com/usage)



---

## 💡 Best Practices

- Start with **Recursive** (Strategy 2) for most use cases
- Use 10-20% chunk overlap for better context
- Test OpenAI strategies on small files first
- Monitor costs at [OpenAI Dashboard](https://platform.openai.com/usage)

---

## 🐛 Troubleshooting

**Module not found:** Activate venv and run `pip install -r requirements.txt`  
**OpenAI errors:** Check `.env` has valid `OPENAI_API_KEY`  
**Rate limits:** Start with small files, monitor [usage](https://platform.openai.com/account/usage)

---



---

## � Tech Stack

**Core Dependencies:**
- **LangChain** - LLM framework and text splitters
- **OpenAI GPT-3.5** - Powers strategies 4-6
- **Rich** - Beautiful terminal output
- **Python-dotenv** - Environment management

**Requirements:**
- Python 3.8+ (3.14+ recommended)
- OpenAI API key (for strategies 4-6)

See `requirements.txt` for full dependency list.

---

## �🚀 Future Enhancements

- [ ] Add RAG (Retrieval Augmented Generation) integration
- [ ] Support for local LLMs (Ollama) as OpenAI alternative
- [ ] Interactive chunk visualization dashboard
- [ ] Performance benchmarking across all strategies
- [ ] Export chunks to JSON/CSV/Parquet
- [ ] Batch processing for multiple files
- [ ] Web interface with Streamlit/Gradio
- [ ] Docker containerization
- [ ] Chunk quality metrics and evaluation
- [ ] Custom splitter configuration UI

##  Resources

- [LangChain Docs](https://python.langchain.com/)
- [Proposition Paper](https://arxiv.org/pdf/2312.06648.pdf)
- [OpenAI API](https://platform.openai.com/docs/)

## 📄 License

MIT License - see [LICENSE](LICENSE) file.

---

<div align="center">

**⭐ If you find this project helpful, please star it on GitHub! ⭐**

Made with ❤️ for the AI/ML community

[![GitHub stars](https://img.shields.io/github/stars/aliiqbal208/advanced-chunking-strategies?style=social)](https://github.com/aliiqbal208/advanced-chunking-strategies)

</div>
