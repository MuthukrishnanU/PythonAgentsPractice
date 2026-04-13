#pip install llama-index-core llama-index-llms-openai python-dotenv

import asyncio
from llama_index.llms.openai import OpenAI
from llama_index.core.agent.workflow import FunctionAgent

#Step 1: Define basic tools as Python functions with descriptive docstrings
def multiply(a: float, b: float) -> float:
    """Useful for multiplying two numbers and returning the product."""
    return a * b
def add(a: float, b: float) -> float:
    """Useful for adding two numbers and returning the sum."""
    return a + b

#Step 2: Initialize the LLM
llm = OpenAI(model="gpt-4o-mini")

#Step 3: Initialize the FunctionAgent with tools and a system prompt
agent = FunctionAgent(tools=[multiply, add], llm=llm, system_prompt="You are a helpful assistant that can perform math operations using tools.")

#Step 4: Run the agent asynchronously
async def main():
    response = await agent.run(user_msg="What is 1234 * 4567?")
    print(f"Agent Response: {response}")

if __name__ == "__main__":
    asyncio.run(main())