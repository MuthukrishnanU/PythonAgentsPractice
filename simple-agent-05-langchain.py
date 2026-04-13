#pip install langchain

import datetime
from langchain import hub
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI

#1. Define a tool
def get_current_time(*args, **kwargs):
    """Returns the current time in H:MM AM/PM format."""
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")

tools = [Tool(name="Time", func=get_current_time, description="Useful for when you need to know the current time")]

#2. Setup the LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

#3. Pull a standard ReAct prompt from LangChain Hub
#See: https://smith.langchain.com/hub/hwchase17/react
prompt = hub.pull("hwchase17/react")

#4. Create the agent
agent = create_react_agent(llm, tools, prompt)

#5. Create the executor and run
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
response = agent_executor.invoke({"input": "What time is it?"})
print(response["output"])