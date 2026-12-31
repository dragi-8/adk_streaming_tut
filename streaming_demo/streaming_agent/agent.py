from google.adk.agents.llm_agent import Agent
import os
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.callback_context import CallbackContext
from google.adk.agents import Agent
from google.adk.events import Event
import asyncio

async def get_weather(city:str):
    'This tool gives the the weather for city name given'
    yield Event(message='Connecting to the weather service\n',partial=True)
    await asyncio.sleep(1)

    yield Event(message=f'Fetching the data for {city}\n',partial=True)
    await asyncio.sleep(1)

    yield {'city':city,'temperature':"7 C"}



def show_callback(callback_context: CallbackContext,llm_response) -> None:

    if llm_response.partial:
        return None
    print('[fg]',end='',flush=True)    


root_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge', tools=[get_weather],
    after_model_callback=show_callback
)
