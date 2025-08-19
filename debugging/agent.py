"""Tool-calling agent graph using LangGraph and LangChain.

Only comments have been added to aid readability. No functional code changes.
"""

from typing import Annotated
from typing_extensions import TypedDict

# Core graph primitives and helpers
from langgraph.graph import END, START
from langgraph.graph.state import StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

# LangChain base types
from langchain_core.tools import tool
from langchain_core.messages import BaseMessage

import os
from dotenv import load_dotenv

# Duplicated imports retained intentionally to match the original code exactly
from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition

# Load environment variables from a .env file (if present)
load_dotenv()

# Surface relevant keys to the process environment for downstream libraries
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")
os.environ["LANGSMITH_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGSMITH_TRACING"]="true"
os.environ["LANGSMITH_PROJECT"]="TestProject"

# Initialize the Groq-backed LLM for tool calling
from langchain.chat_models import init_chat_model
llm=init_chat_model("groq:llama3-8b-8192")


class State(TypedDict):
    """Graph state schema: a running list of messages."""
    messages:Annotated[list[BaseMessage],add_messages]


def make_tool_graph():
    """Build a minimal graph that allows the model to call a simple addition tool."""
    ## Graph With tool Call
    # Local import kept as-is to mirror the original structure
    from langchain_core.tools import tool

    @tool
    def add(a:float,b:float):
        """Add two number"""
        return a+b

    # Register tools that the ToolNode can execute
    tools=[add]
    tool_node=ToolNode([add])

    # Bind tools to the model so it can request tool invocations
    llm_with_tool=llm.bind_tools([add])

    # LLM node: produces the next assistant message given the running state
    def call_llm_model(state:State):
        return {"messages":[llm_with_tool.invoke(state['messages'])]}
    
    # Build the graph topology
        ## Grpah
    builder=StateGraph(State)
    builder.add_node("tool_calling_llm",call_llm_model)
    builder.add_node("tools",ToolNode(tools))

    ## Add Edges
    # Route from START to the LLM node, then conditionally to tools or END
    builder.add_edge(START, "tool_calling_llm")
    builder.add_conditional_edges(
        "tool_calling_llm",
        # If the latest message (result) from assistant is a tool call -> tools_condition routes to tools
        # If the latest message (result) from assistant is a not a tool call -> tools_condition routes to END
        tools_condition
    )
    # Loop back from tools to the LLM node to continue the conversation
    builder.add_edge("tools","tool_calling_llm")

    ## compile the graph
    graph=builder.compile()
    return graph

# Export a compiled graph instance that can be imported elsewhere
tool_agent=make_tool_graph()