from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
import os
from dotenv import load_dotenv

load_dotenv()  # load variables from .env into os.environ

# Web Search Agent
web_search_agent = Agent(
      name="Web Search Agent",
      role="Search the web for information",
      model=Groq(
            id="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY")
      ),
      tools=[DuckDuckGo()],
      instructions=["Always include sources"],
      show_tools_calls=True,
      markdown=True
)

# Finance Agent
finance_agent = Agent(
      name="Finance AI Agent",
      model=Groq(
            id="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY")
      ),
      tools=[YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True   # 👈 Added this
      )],
      instructions=["Use tables and pie charts to display the data"],
      show_tools_calls=True,   # 👈 fixed typo
      markdown=True
)

# Multi-Agent Orchestrator
multi_AI_agent = Agent(
      team=[web_search_agent, finance_agent],
      model=Groq(
            id="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY")
      ),
      instructions=[
            "Always include sources",
            "Use tables and pie charts to display the data"
      ],
      show_tools_calls=True,
      markdown=True
)

# Run query
multi_AI_agent.print_response(
      "Summarize analyst recommendations and share the latest news for NVDA",
      stream=True
)
