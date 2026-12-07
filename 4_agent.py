import os
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from ddgs import DDGS
from ddgs.exceptions import DDGSException
import requests
from langchain.agents import create_tool_calling_agent, AgentExecutor
from dotenv import load_dotenv

os.environ['LANGCHAIN_PROJECT'] = 'ReAct Agent'

load_dotenv()

@tool
def search_web(query: str) -> str:
    """Search the web and return relevant results."""
    try:
        results = DDGS().text(query, max_results=5)
    except DDGSException as error:
        if str(error) == "No results found.":
            return f"No search results found for: {query}"
        raise

    if not results:
        return f"No search results found for: {query}"

    return "\n\n".join(
        f"Title: {result.get('title', '')}\n"
        f"URL: {result.get('href', '')}\n"
        f"Snippet: {result.get('body', '')}"
        for result in results
    )

@tool
def get_weather_data(city: str) -> str:
  """
  This function fetches the current weather data for a given city
  """

  access_key = os.getenv("WEATHERSTACK_API_KEY")
  if not access_key:
    return "WEATHERSTACK_API_KEY is not set."

  url = f"https://api.weatherstack.com/current?access_key={access_key}&query={city}"

  response = requests.get(url)

  return response.json()

llm = ChatGroq(model="openai/gpt-oss-120b")

tools = [search_web, get_weather_data]

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Use the available tools when needed."),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

agent = create_tool_calling_agent(llm, tools, prompt)

# Step 4: Wrap it with AgentExecutor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=5
)

# What is the release date of Dhadak 2?
# What is the current temp of gurgaon
# Identify the birthplace city of Kalpana Chawla (search) and give its current temperature.

# Step 5: Invoke
response = agent_executor.invoke({"input": "Identify the birthplace city of Kalpana Chawla (search) and give its current temperature."})
print(response)

print(response['output'])