# Agentic AI Research Assistant (LangChain)

A beginner-friendly but **real agentic AI** sample project using **LangChain + OpenAI + Tavily Search**.

Unlike a single LLM call, this project uses a **ReAct-style agent loop**:
- **Reason** about what to do next
- **Act** by calling tools (web search)
- **Observe** tool output
- Continue until it has a good final answer

So it demonstrates:
- Tool usage
- Multi-step decision flow
- Goal-driven response generation

---

## Project Structure

```text
.
├── README.md
├── requirements.txt
├── .env.example
└── src
    └── main.py
```

---

## Setup

### Prerequisites
- Python 3.10+
- OpenAI API key
- Tavily API key

### Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Configure environment

```bash
cp .env.example .env
```

Then add your keys in `.env`:

```env
OPENAI_API_KEY=your_openai_key_here
TAVILY_API_KEY=your_tavily_key_here
OPENAI_MODEL=gpt-4o-mini
```

---

## 4) Run

```bash
python src/main.py
```

Example prompt:

```text
Latest trends in AI for healthcare in 2026
```