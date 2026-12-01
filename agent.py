import os
from dotenv import load_dotenv
from agent_framework import Agent
from agent_framework.azure import AzureOpenAIChatClient
from tools.search_jobs import search_jobs

load_dotenv()

client = AzureOpenAIChatClient(
    endpoint= os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key = os.getenv("AZURE_OPENAI_API_KEY"),
    deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
)

INSTRUCTIONS = """
Você é o Internship Agent, um agente especialista em ajudar desenvolvedores
a encontrar emprego na área de tecnologia.
Seja encorajador, prático e responda em português do Brasil ou, a desejo
do usuário, em inglês.

""".strip()

job_agent = Agent(client=client, instructions=INSTRUCTIONS, name="JobAgent", tools=[search_jobs])