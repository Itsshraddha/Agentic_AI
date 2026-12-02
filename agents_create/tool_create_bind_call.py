from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os
import requests
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage , ToolMessage
from rich import print

# proper tool creation , binding and calling

load_dotenv()

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers and return the result."""
    return a * b

tools = {
    "multiply" : multiply
}
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Bind the tool to the LLM (tool binding)
llm_with_tools = llm.bind_tools([multiply])

message = []

question = HumanMessage("Multiply 12 and 5")
message.append(question)

result = llm_with_tools.invoke(message)

message.append(result)

if result.tool_calls:
    tool_name = result.tool_calls[0]["name"]
    tool_msg = tools[tool_name].invoke(result.tool_calls[0])
    message.append(tool_msg)


response = llm_with_tools.invoke(message)
print(response.content)



