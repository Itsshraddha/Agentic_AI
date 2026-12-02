from langchain.tools import tool
# we create a function with a decorator @tool
""" A custom tool is a function that you create yourself and make available to an LLM or LangChain agent so it can perform a specific task."""

@tool
def uppar_case(text: str) -> str:
    """Convert the given text to uppercase."""
    return text.upper()


result = uppar_case.invoke({"text" : "vastegunehuiye"})

print(result)