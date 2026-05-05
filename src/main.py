import os

from dotenv import load_dotenv
from langchain.agents import AgentType, initialize_agent
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI


def validate_env() -> None:
    """Validate required environment variables before running."""
    required = ["OPENAI_API_KEY", "TAVILY_API_KEY"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        missing_str = ", ".join(missing)
        raise ValueError(
            f"Missing required environment variables: {missing_str}. "
            "Please copy .env.example to .env and fill in your keys."
        )


def build_agent():
    """Create a LangChain ReAct-style agent with web-search tooling."""
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    llm = ChatOpenAI(model=model_name, temperature=0)

    search_tool = TavilySearchResults(max_results=5)
    tools = [search_tool]

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True,
        handle_parsing_errors=True,
    )
    return agent


def run_cli() -> None:
    """Interactive CLI for trying the agent with multiple prompts."""
    print("Agentic AI Research Assistant (LangChain)")
    print("Type your question and press Enter.")
    print("Type 'exit' to quit.\n")

    agent = build_agent()

    while True:
        query = input("You: ").strip()
        if not query:
            continue
        if query.lower() in {"exit", "quit"}:
            print("Goodbye")
            break

        try:
            result = agent.run(query)
            print("\nAssistant:")
            print(result)
            print()
        except Exception as exc:
            print(f"\nError while running agent: {exc}\n")


if __name__ == "__main__":
    load_dotenv()
    validate_env()
    run_cli()