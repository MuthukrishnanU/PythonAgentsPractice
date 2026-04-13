#pip install langchain langchain-openai python-dotenv langgraph

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.agents import create_react_agent

# Load your API key from a .env file
load_dotenv()

# 1. Define a tool the agent can call
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

# 2. Initialize the LLM (e.g., GPT-4o)
model = ChatOpenAI(model="gpt-4o", temperature=0)

# 3. Create the agent by binding the model to the tools
# Using LangGraph's create_react_agent for modern implementation
tools = [get_weather]
agent_executor = create_react_agent(model, tools)

# 4. Run the agent with a query
response = agent_executor.invoke({
 "messages": [{"role": "user", "content": "What is the weather in San Francisco?"}]
})

# Print the last message from the agent
print(response["messages"][-1].content)