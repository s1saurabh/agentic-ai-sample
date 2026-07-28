# Agentic AI Tutorial with LangChain: ReAct Research Agent (OpenAI + Tavily Search)

**Agentic AI Python tutorial** for beginners: build a **ReAct-style agent** with **LangChain**, **OpenAI**, and **Tavily web search**. Learn the loop **Reason → Act (tools) → Observe → Answer**—not just a single chat completion.

> **Lab 2** in the [AI · Agents · MCP learning path](https://github.com/saurabhahuja71/learning-path#7-ai--agents--mcp) · Audience: intermediate beginners · Time: ~45–90 minutes · Level: intermediate · Requires API keys

## What is “agentic” AI?

A normal LLM call answers once. An **agent**:

1. **Reasons** about the next step  
2. **Acts** by calling tools (here: web search)  
3. **Observes** tool results  
4. Repeats until it can give a final answer  

This sample uses LangChain’s `ZERO_SHOT_REACT_DESCRIPTION` agent with **TavilySearchResults**.

**SEO keywords:** *agentic AI tutorial*, *LangChain ReAct agent example*, *LangChain OpenAI tools*, *Tavily search agent*, *Python AI agent for beginners*, *multi-step LLM tool use*.

## Features

- Interactive CLI research assistant  
- Web search tool (Tavily)  
- Configurable OpenAI model (`gpt-4o-mini` default)  
- Env validation with clear errors  
- Verbose agent traces for learning  

## Prerequisites

- Python **3.10+**  
- [OpenAI API key](https://platform.openai.com/api-keys)  
- [Tavily API key](https://tavily.com/)  
- Comfort with virtualenvs  

**Previous labs:** [mcp-demo](https://github.com/saurabhahuja71/mcp-demo) (tools protocol) · [agenterm](https://github.com/saurabhahuja71/agenterm) (local agent UX)

## Project structure

```text
agentic-ai-sample/
├── README.md
├── requirements.txt
├── .env.example
└── src/main.py
```

## Quick start

```bash
git clone https://github.com/saurabhahuja71/agentic-ai-sample.git
cd agentic-ai-sample

python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# edit .env — never commit real keys
```

`.env` example:

```env
OPENAI_API_KEY=your_openai_key_here
TAVILY_API_KEY=your_tavily_key_here
OPENAI_MODEL=gpt-4o-mini
```

Run:

```bash
python src/main.py
```

Example prompts:

```text
Latest trends in AI for healthcare in 2026
What is Model Context Protocol (MCP) in one paragraph?
```

Type `exit` to quit.

## How the code works

```text
User question
  → ChatOpenAI (LLM)
  → ReAct agent loop
       → may call TavilySearchResults
       → reads snippets
  → final natural-language answer
```

Key pieces in `src/main.py`:

- `validate_env()` — fail fast if keys missing  
- `build_agent()` — LLM + tools + `initialize_agent`  
- `run_cli()` — REPL loop  

## Cost & safety notes

- Each run can call the LLM **and** search APIs (usage fees).  
- Do not paste secrets into prompts.  
- Prefer small models for learning (`gpt-4o-mini`).  
- This is **not** production RAG (see Lab 3 for Redis RAG patterns).

## Lab exercises

1. Change `max_results` on Tavily and compare answer quality.  
2. Add a second tool (e.g. calculator) and a math+search question.  
3. Log each tool call to a file for a lab report.  
4. Swap the system prompt style via agent kwargs / custom prefix.  
5. Write a short comparison: **agenterm (local tools)** vs **this cloud ReAct agent**.

## Learning path

| # | Lab | Focus |
|---|-----|--------|
| 0 | [mcp-demo](https://github.com/saurabhahuja71/mcp-demo) | MCP server tools |
| 1 | [agenterm](https://github.com/saurabhahuja71/agenterm) | Terminal agent client |
| **2 (this)** | agentic-ai-sample | LangChain ReAct + search |
| 3 | [workshop-redis-ai](https://github.com/saurabhahuja71/workshop-redis-ai) | Redis vectors, RAG, cache |

Hub: [learning-path](https://github.com/saurabhahuja71/learning-path)

## FAQ — LangChain agents for students

**ReAct vs plain chat?**  
ReAct interleaves reasoning with tool calls; plain chat cannot fetch live web data by itself.

**Can I use Ollama instead of OpenAI?**  
Possible with compatible chat APIs; this sample is wired for OpenAI via `langchain-openai`.

**Why is the agent verbose?**  
`verbose=True` prints the thought/action trace—gold for learning.

## Topics / SEO tags

`agentic-ai` `langchain` `react-agent` `openai` `tavily` `python` `llm-tools` `tutorial` `ai-agent` `education` `research-assistant` `college`

## Author

[Saurabh Ahuja](https://github.com/saurabhahuja71) · [learning-path](https://github.com/saurabhahuja71/learning-path)

## License

Educational sample. LangChain and API providers have their own terms.
