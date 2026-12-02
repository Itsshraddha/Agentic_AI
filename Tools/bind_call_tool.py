from langchain.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from rich import print
load_dotenv()
# we create a function with a decorator @tool
""" A custom tool is a function that you create yourself and make available to an LLM or LangChain agent so it can perform a specific task."""

#  creating a tool 
@tool
def uppar_case(text: str) -> str:
    """Convert the given text to uppercase."""
    return f"your uppar case text : {text.upper()}"

# llm
llm = ChatGroq(model="openai/gpt-oss-120b")
llm_with_tool = llm.bind_tools([uppar_case])

# llm decides which tool to use
result =  llm_with_tool.invoke("use the uppar_case tool to make the text in upparcase : 'sarangeo'")

if result.tool_calls:
    tool_call =result.tool_calls[0]
    tool_result =uppar_case.invoke(tool_call['args'])

    # send back to llm
    final_response = llm.invoke(
        f"The Uppar Case form of text is {tool_result}"
    )

    print(final_response.content)