#pip install -U langgraph langchain_openai

from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

#Define Agent State
class State(TypedDict):
    # 'add_messages' ensures new messages are appended rather than overwritten
    messages: Annotated[list, add_messages]

#Create Node Function:
llm = ChatOpenAI(model="gpt-4o")
def chatbot_node(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

#Build and Compile Graph:

# Initialize the graph with our State schema
graph_builder = StateGraph(State)

# Add the chatbot node
graph_builder.add_node("chatbot", chatbot_node)

# Define the flow: Start -> Chatbot -> End
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# Compile the graph into an executable application
app = graph_builder.compile()

##Run The Agent
user_input = {"messages": [("user", "What is LangGraph?")]}
for event in app.stream(user_input):
    for value in event.values():
        print("Assistant:", value["messages"][-1].content)