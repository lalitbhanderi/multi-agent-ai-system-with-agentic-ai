# pip install agno==2.5.7 google-genai==1.49.0 tavily-python==0.7.23

from agno.agent import Agent
from agno.team import Team
from agno.models.google import Gemini
from agno.tools.tavily import TavilyTools

import os
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


# Retry Wrapper
def run_with_retry(func, max_retries=3, delay=2):
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            print(f"Error: {e}")
            print(f"Retry {attempt + 1}/{max_retries}")
            time.sleep(delay)

    print("Max retries reached")


# Research Agent
researcher = Agent(
    name="Researcher",
    role="Search the internet and gather factual information",
    model=Gemini(id="gemini-2.5-flash", api_key=GEMINI_API_KEY),
    tools=[TavilyTools(api_key=TAVILY_API_KEY)],
    instructions=[
        "Search the internet carefully.",
        "Always include sources and links.",
        "Return structured research notes.",
    ],
    markdown=True
)


# Writer Agent
writer = Agent(
    name="Writer",
    role="Write engaging well structured articles",
    model=Gemini(id="gemini-2.5-flash", api_key=GEMINI_API_KEY),
    instructions=[
        "Write professional engaging content.",
        "Only use the researcher's information.",
        "Do not hallucinate facts.",
    ],
    markdown=True,
)


# Team Leader
team_lead = Team(
    name="Content Team Lead",
    members=[researcher, writer],
    model=Gemini(id="gemini-2.5-flash", api_key=GEMINI_API_KEY),
    instructions=[
        "First ask the researcher to gather information.",
        "Then give the research to the writer.",
        "Return a well formatted article.",
    ],
    markdown=True
)


print("Multi-Agent Team Ready")
query = "Write a comprehensive article about the latest advancements in AI Agents"
run_with_retry(
    lambda: team_lead.print_response(query, stream=True), 
    max_retries=1
)