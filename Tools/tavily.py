from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
# using tavily api tool from langchain

search_tool = TavilySearchResults(max_result = 5)

prompt = ChatPromptTemplate.from_template(
"You are a helpful news reporter and AI assistant , summarize and explain the {news} in simple language in simple paragraphs"
)

llm = ChatGroq(model = "openai/gpt-oss-120b", temperature=0)

chain = prompt | llm | StrOutputParser()

tool = search_tool.run("what is cyclone arnav ?")

result = chain.invoke({"news":tool})

print(result)
