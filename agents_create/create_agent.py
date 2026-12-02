import os 
import requests
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.tools import tool
from tavily import TavilyClient
from rich import print
from langchain.agents import create_agent

@tool
def get_weather(city:str)-> str:
    """Get your city's weather"""
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    name = data["name"]
    des = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    speed= data["wind"]["speed"]

    return f"city: {name} , temprature: {temp}, description: {des}, Wind_speed: {speed} \n\n"


#  creating tool for tavily api 
@tool
def get_news(city: str) -> str:
    """Get news about your city"""
    tavily_client = TavilyClient(os.getenv("TAVILY_API_KEY"))
    
    response = tavily_client.search(
        query=f"Latest news in {city}",
        max_results=3,
        search_depth="basic",
    )
    result = response.get('results',[])

    if not result:
        return "No news found !"

    news_list = []

    for r in result:
        title = r.get("title","No title")
        url = r.get("url","")
        snippet = r.get("content","")

        news_list.append(
            f"• {title}\n 🔗{url}\n 📋{snippet}"
        )

    return f"Latest news in {city}:\n\n" + "\n\n".join(news_list)
    

#  llm 
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0)


agent = create_agent(model=llm, tools= [get_weather,get_news],
                     system_prompt="You are helpful city assistant")

while True:
    user_input = input("You : ")
    if user_input.lower() == "exit":
        break
    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_input}]}
    )
    print(result['messages'][-1].content)