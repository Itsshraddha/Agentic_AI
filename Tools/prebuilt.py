from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from dotenv import load_dotenv



result = DuckDuckGoSearchRun()

final_response = result.invoke("Expalin Jio IPO")

print(final_response)