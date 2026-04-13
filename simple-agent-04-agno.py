#pip install agno

import os
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools

OPENAI_API_KEY=os.environ.get("OPENAI_API_KEY")

# Initialize the agent
agent = Agent(
    model=OpenAIChat(id="gpt-4o"), # Specify the LLM model
    tools=[DuckDuckGoTools()], # Add external tools
    instructions=[ # Set behavioral guidelines
    "Search the web for the user's query.",
    "Always include your sources.",
    "Provide a short, factual answer."
    ],
    markdown=True, # Format output as markdown
    show_tool_calls=True # Display tool usage in the terminal
)

# Run the agent
agent.print_response("What are the latest breakthroughs in fusion energy?")